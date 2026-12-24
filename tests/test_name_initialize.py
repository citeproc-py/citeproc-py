from io import BytesIO

import pytest

from citeproc import Citation, CitationItem, CitationStylesBibliography, CitationStylesStyle, formatter
from citeproc.source.json import CiteProcJSON


def _cite(element, reference):
    style = CitationStylesStyle(BytesIO(f'''
        <style xmlns="http://purl.org/net/xbiblio/csl" class="in-text" version="1.0">
          <citation><layout>{element}</layout></citation>
        </style>
    '''.encode()), validate=False)
    source = CiteProcJSON([{'id': 'item', 'type': 'book', **reference}])
    bibliography = CitationStylesBibliography(style, source, formatter.plain)
    citation = Citation([CitationItem('item')])
    bibliography.register(citation)
    return str(bibliography.cite(citation, lambda item: None))


@pytest.mark.parametrize('given, initialize_with, expected', [
    # the example from the CSL specification
    ('James T Kirk', '.', 'James T. Kirk'),
    ('John Ronald', '. ', 'John Ronald'),
    ('J. R. Tolkien', '.', 'J.R. Tolkien'),
    ('Jean-Paul', '.', 'Jean-Paul'),
    ('J-P', '.', 'J.-P.'),
    ('Maria e S', '. ', 'Maria e S.'),
])
def test_initialize_false_keeps_full_given_names(given, initialize_with, expected):
    element = f'''<names variable="author">
        <name initialize="false" initialize-with="{initialize_with}"/>
    </names>'''
    author = {'family': 'Doe', 'given': given}

    assert _cite(element, {'author': [author]}) == f'{expected} Doe'


def test_given_names_are_initialized_by_default():
    element = '<names variable="author"><name initialize-with="."/></names>'
    author = {'family': 'Kirk', 'given': 'James T'}

    assert _cite(element, {'author': [author]}) == 'J.T. Kirk'
