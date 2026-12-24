from io import BytesIO

import pytest

from citeproc import Citation, CitationItem, CitationStylesBibliography, CitationStylesStyle, formatter
from citeproc.source.json import CiteProcJSON


def _cite(element, reference, locale):
    style = CitationStylesStyle(BytesIO(f'''
        <style xmlns="http://purl.org/net/xbiblio/csl" class="in-text" version="1.0" default-locale="{locale}">
          <citation><layout>{element}</layout></citation>
        </style>
    '''.encode()), validate=False)
    source = CiteProcJSON([{'id': 'item', 'type': 'book', **reference}])
    bibliography = CitationStylesBibliography(style, source, formatter.plain)
    citation = Citation([CitationItem('item')])
    bibliography.register(citation)
    return str(bibliography.cite(citation, lambda item: None))


@pytest.mark.parametrize('locale, number, expected', [
    ('en-US', 1, '1st'),
    ('en-US', 11, '11th'),
    ('en-US', 21, '21st'),
    ('en-US', 101, '101st'),
    # "ordinal-11" to "ordinal-13" match the last two digits
    ('en-US', 111, '111th'),
    ('en-US', 112, '112th'),
    ('en-US', 1013, '1013th'),
    # match="last-two-digits" on "ordinal-02", so not for 22
    ('nl-NL', 2, '2de'),
    ('nl-NL', 22, '22ste'),
    ('nl-NL', 102, '102de'),
    ('nl-NL', 111, '111de'),
    # match="whole-number" on "ordinal-01"
    ('fr-FR', 1, '1ʳᵉ'),
    ('fr-FR', 21, '21ᵉ'),
    ('fr-FR', 101, '101ᵉ'),
])
def test_ordinal_suffix(locale, number, expected):
    element = '<number variable="edition" form="ordinal"/>'

    assert _cite(element, {'edition': str(number)}, locale) == expected
