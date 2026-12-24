from io import BytesIO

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


AUTHORS = [{'family': family} for family in ('Doe', 'Roe', 'Poe', 'Low')]
EDITORS = [{'family': family} for family in ('Kay', 'Lee')]


def test_count_without_et_al():
    element = '<names variable="author"><name form="count"/></names>'

    assert _cite(element, {'author': AUTHORS}) == '4'


def test_count_with_et_al():
    element = '<names variable="author"><name form="count" et-al-min="4" et-al-use-first="2"/></names>'

    assert _cite(element, {'author': AUTHORS}) == '2'
    assert _cite(element, {'author': AUTHORS[:3]}) == '3'


def test_count_is_summed_over_the_name_variables():
    element = '<names variable="author editor"><name form="count"/><label prefix=" "/></names>'

    assert _cite(element, {'author': AUTHORS, 'editor': EDITORS}) == '6'
