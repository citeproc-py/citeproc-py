from io import BytesIO
from itertools import chain, combinations
from unittest import TestCase

from citeproc import (
    Citation,
    CitationItem,
    CitationStylesBibliography,
    CitationStylesStyle,
    formatter,
    source,
)

template = {
        'type': 'book',
        'title': 'La Rettorica',
        'author': [{'literal': 'Brunetto Latini'}],
        'issued': {'date-parts': [[1968]]},
        'editor': [{'literal': 'Francesco Maggini'}],
        'publisher': 'Le Monnier',
        'location': 'Firenze',
    }


def _pp(string):
    # The edition renders as an ordinal (e.g. "2nd edn"); its word position
    # varies by locale, but it is the only token that starts with a digit (the
    # year is parenthesized), so pick that token out.
    return next(word for word in string.split(' ') if word[:1].isdigit())


class TestBibliographyGeneration(TestCase):
    def test_given_name_particles_do_not_get_initialization_markers(self):
        style = CitationStylesStyle(BytesIO(b'''
            <style xmlns="http://purl.org/net/xbiblio/csl" version="1.0">
              <citation><layout><text variable="title"/></layout></citation>
              <bibliography>
                <layout>
                  <names variable="author">
                    <name initialize-with=". " name-as-sort-order="all"
                          and="symbol" delimiter-precedes-last="always"/>
                  </names>
                </layout>
              </bibliography>
            </style>
        '''), validate=False)
        entries = source.json.CiteProcJSON([{
            'id': 'book',
            'type': 'book',
            'author': [
                {'given': 'Esther van den', 'family': 'Berg'},
                {'given': 'Johannes J. M. de', 'family': 'Hart'},
            ],
        }])
        bibliography = CitationStylesBibliography(style, entries, formatter.plain)
        bibliography.register(Citation([CitationItem('book')]))

        assert bibliography.bibliography() == ['Berg, E. van den, & Hart, J. J. M. de']

    def test_generate(self):
        expected_ordinals = {
            'en-US': {0: '1st', 1: '2nd', 3: '4th', 19: '20th'},
            'de-DE': {0: '1.', 9: '10.'},
            'es-ES': {0: '1.ª'},
            'fr-FR': {0: '1ʳᵉ', 9: '10ᵉ'},
            'hi-IN': {0: '1वाँ'},
            'it-IT': {0: '1º'}
        }

        for lg, ordinals in expected_ordinals.items():
            bib_style = CitationStylesStyle('harvard-cite-them-right', lg)
            entries = []
            for edition in range(1, 26):
                template['id'] = str(edition)
                template['edition'] = edition
                entries.append(template.copy())
            bib = source.json.CiteProcJSON(entries)
            bibliography = CitationStylesBibliography(bib_style, bib, formatter.plain)
            citations = [CitationItem(str(x)) for x in range(1, 26)]
            bibliography.register(Citation(citations))
            generated_ordinals = [_pp(x) for x in bibliography.style.render_bibliography(citations)]

            for index, expected_value in ordinals.items():
                assert generated_ordinals[index] == expected_value, (
                    f'Failed for {lg} at index {index}. Expected: {expected_value}, Got: {generated_ordinals[index]}'
                )

    def test_generation_without_keys(self):
        """Test generating citations with all subsets of fields missing"""

        def _powerset(iterable):
            s = list(iterable)
            return chain.from_iterable(combinations(s, r) for r in range(len(s) + 1))

        def _test_generation(data):
            bib = source.json.CiteProcJSON([data])
            assert bib is not None

        for subset in _powerset(template.items()):
            subset = dict(subset)
            if subset:
                _test_generation(subset)

    def test_ordinals_with_embedded_locale(self):
        """chicago-author-date has an embedded <locale xml:lang="en"> that defines
        editor/translator terms but no ordinal terms.  Ordinals must still be
        resolved from the file-based en-US locale data.
        Regression test for https://github.com/citeproc-py/citeproc-py/issues/183."""

        try:
            import citeproc_styles  # ruff: ignore[unused-import]
        except ImportError:
            self.skipTest('citeproc-py-styles (provides citeproc_styles package) not installed')

        bib_style = CitationStylesStyle('chicago-author-date', 'en-US')

        entries = [
            {
                'id': str(n),
                'type': 'book',
                'title': 'Some Book',
                'author': [{'family': 'Smith', 'given': 'John'}],
                'issued': {'date-parts': [[2020]]},
                'publisher': 'Publisher',
                'publisher-place': 'New York',
                'edition': n,
            }
            for n in range(1, 5)
        ]

        bib = source.json.CiteProcJSON(entries)
        bibliography = CitationStylesBibliography(bib_style, bib, formatter.plain)
        citations = [CitationItem(str(x)) for x in range(1, 5)]
        bibliography.register(Citation(citations))
        rendered = bibliography.style.render_bibliography(citations)

        # The ordinal edition token is the 6th whitespace-delimited word, e.g.:
        # "Smith, John. 2020. Some Book. 2nd ed. New York: Publisher."
        ordinals = [r.split()[5] for r in rendered]
        assert ordinals[0] == '1st', f"Expected '1st', got '{ordinals[0]}'"
        assert ordinals[1] == '2nd', f"Expected '2nd', got '{ordinals[1]}'"
        assert ordinals[2] == '3rd', f"Expected '3rd', got '{ordinals[2]}'"
        assert ordinals[3] == '4th', f"Expected '4th', got '{ordinals[3]}'"
