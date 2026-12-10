import os
from warnings import warn

from lxml import etree

from . import LOCALES_PATH, SCHEMA_PATH, STYLES_PATH
from .formatter import html
from .model import CitationStylesElement

_INPUT_YEAR_SUFFIX_ORIGINALLY_ABSENT = object()


class CitationStylesXML:
    def __init__(self, f, validate=True):
        lookup = etree.ElementNamespaceClassLookup()
        namespace = lookup.get_namespace('http://purl.org/net/xbiblio/csl')
        namespace[None] = CitationStylesElement
        namespace.update(dict([(cls.__name__.replace('_', '-').lower(), cls)
                               for cls in CitationStylesElement.__subclasses__()]))

        self.parser = etree.XMLParser(remove_comments=True, encoding='UTF-8',
                                      no_network=True)
        self.parser.set_element_class_lookup(lookup)
        self.xml = etree.parse(f, self.parser)  # , base_url=".")
        if validate:
            self.schema = etree.RelaxNG(etree.parse(SCHEMA_PATH))
            if not self.schema.validate(self.xml):
                err = self.schema.error_log
                # raise Exception("XML file didn't pass schema validation:\n%s" % err)
                warn(f"XML file didn't pass schema validation:\n{err}",
                     stacklevel=2)
                # TODO: proper error reporting
        self.root = self.xml.getroot()


class CitationStylesLocale(CitationStylesXML):
    def __init__(self, locale, validate=True):
        locale_path = os.path.join(LOCALES_PATH, f'locales-{locale}.xml')
        try:
            super().__init__(locale_path, validate=validate)
        except OSError:
            raise ValueError(f"'{locale}' is not a known locale") from None


class CitationStylesStyle(CitationStylesXML):
    def __init__(self, style, locale=None, validate=True):
        style_src = None

        try:
            # lxml can take file-like objects, so check if we are dealing with
            # strings first
            if not isinstance(style, str):
                pass  # pass through for a generic handling below
            # It could still be a URL etc, first check if style is a path that exists
            elif os.path.exists(style):
                style_src = style
            else:
                # Try bundled styles
                bundled_path = os.path.join(STYLES_PATH, f'{style}.csl')
                if os.path.exists(bundled_path):
                    style_src = bundled_path
                else:
                    # Try to load from citeproc-py-styles if available
                    try:
                        import citeproc_styles  # ruff: ignore[unused-import]
                    except ImportError:
                        # citeproc-py-styles not installed, raise with helpful message
                        raise ValueError(
                            f"'{style}' not found in bundled styles ({STYLES_PATH}). "
                            f"To access more styles, install the citeproc-py-styles package with: "
                            f"pip install citeproc-py-styles"
                        ) from None
                    try:
                        from citeproc_styles import get_style_filepath
                        style_src = get_style_filepath(style)
                    except (KeyError, FileNotFoundError):
                        # Style not found in citeproc-py-styles
                        raise ValueError(
                            f"'{style}' not found in bundled styles ({bundled_path}) "
                            f"or in citeproc-py-styles package"
                        ) from None
        except TypeError:
            pass

        if style_src is None:
            if style:
                # Assume it's a file-like object or string containing XML data
                style_src = style
            else:
                # If we couldn't find the style anywhere, raise an error
                raise ValueError(f"'{style}' is not a known style")

        try:
            super().__init__(style_src, validate=validate)
        except OSError:
            raise ValueError(f"'{style}' is not a known style") from None
        if locale is None:
            locale = self.root.get('default-locale', 'en-US')
        self.root.set_locale_list(locale, validate=validate)

    def has_bibliography(self):
        return self.root.bibliography is not None

    def render_citation(self, citation, cites, callback=None):
        return self.root.citation.render(citation, cites, callback)

    def sort_bibliography(self, citation_items):
        return self.root.bibliography.sort(citation_items)

    def render_bibliography(self, citation_items):
        return self.root.bibliography.render(citation_items)


class CitationStylesBibliography:
    def __init__(self, style, source, formatter=html):
        self.style = style
        self.source = source
        self.formatter = self.style.root.formatter = formatter
        self.keys = []
        self.items = []
        self._cites = []
        self._needs_disambig = False
        self._generated_year_suffixes: dict[str, tuple[object, str]] = {}

    def _reset_disambiguation_state(self):
        """Remove prior disambiguation annotations before a fresh pass."""
        for item in self.items:
            item.reference.pop('_disambig', None)

        for item_id, (original, generated) in (
                self._generated_year_suffixes.items()):
            reference = self.source.get(item_id)
            if (reference is None
                    or reference.get(
                        'year_suffix', _INPUT_YEAR_SUFFIX_ORIGINALLY_ABSENT,
                    )
                    != generated):
                continue
            if original is _INPUT_YEAR_SUFFIX_ORIGINALLY_ABSENT:
                reference.pop('year_suffix', None)
            else:
                reference['year_suffix'] = original

        self._generated_year_suffixes.clear()

    def _set_disambiguation_year_suffix(self, item_id: str, suffix: str):
        """Set a generated suffix while preserving the original input value."""
        reference = self.source[item_id]
        if item_id in self._generated_year_suffixes:
            original = self._generated_year_suffixes[item_id][0]
        else:
            original = reference.get(
                'year_suffix', _INPUT_YEAR_SUFFIX_ORIGINALLY_ABSENT,
            )

        reference['year_suffix'] = suffix
        self._generated_year_suffixes[item_id] = (original, suffix)

    def register(self, citation, callback=None):
        citation.bibliography = self
        for item in citation.cites:
            if item.key in self.source:
                if item.key not in self.keys:
                    self.keys.append(item.key)
                    self.items.append(item)
            elif callback is not None:
                callback(item)
        self._needs_disambig = True

    def sort(self):
        self.items = self.style.sort_bibliography(self.items)
        self.keys = [item.key for item in self.items]
        self._needs_disambig = True

    def _ensure_disambiguated(self):
        if self._needs_disambig:
            from .disambig import Disambiguation
            Disambiguation(self).run()
            self._needs_disambig = False

    def cite(self, citation, callback):
        self._ensure_disambiguated()
        return self.style.render_citation(citation, self._cites, callback)

    def bibliography(self):
        self._ensure_disambiguated()
        return self.style.render_bibliography(self.items)
