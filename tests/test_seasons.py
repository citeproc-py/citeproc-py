from io import BytesIO

from citeproc import (
    Citation,
    CitationItem,
    CitationStylesBibliography,
    CitationStylesStyle,
    formatter,
)
from citeproc.source.json import CiteProcJSON

STYLE = '''\
<style xmlns="http://purl.org/net/xbiblio/csl" class="in-text" version="1.0">
  <info><title>Test</title><id>test</id></info>
  <locale>
    <terms>
      <term name="only-long">long</term>
      <term name="with-short">long</term>
      <term name="with-short" form="short">short</term>
      <term name="with-verb">long</term>
      <term name="with-verb" form="verb">verb</term>
    </terms>
  </locale>
  <citation><layout>{layout}</layout></citation>
</style>
'''

MONTH_YEAR = '''\
<date variable="issued">
  <date-part name="month" form="{form}" suffix=" "/>
  <date-part name="year"/>
</date>
'''


def cite(layout, issued=None, output=formatter.plain):
    style = CitationStylesStyle(BytesIO(STYLE.format(layout=layout).encode()),
                                validate=False)
    source = CiteProcJSON([{'id': 'item', 'type': 'book',
                            'issued': issued or {'date-parts': [[2019]]}}])
    bibliography = CitationStylesBibliography(style, source, output)
    citation = Citation([CitationItem('item')])
    bibliography.register(citation)
    return str(bibliography.cite(citation, lambda item: None))


def check_season(season, form, expected, **options):
    result = cite(MONTH_YEAR.format(form=form),
                  {'date-parts': [[2019]], 'season': season}, **options)
    assert result == expected, f'{result!r} != {expected!r}'


def test_term_falls_back_to_another_form():
    for name, form, expected in [('only-long', 'short', 'long'),
                                 ('only-long', 'symbol', 'long'),
                                 ('only-long', 'verb-short', 'long'),
                                 ('with-short', 'symbol', 'short'),
                                 ('with-short', 'verb', 'long'),
                                 ('with-verb', 'verb-short', 'verb')]:
        result = cite(f'<text term="{name}" form="{form}"/>')
        assert result == expected, f'{name}, {form}: {result!r}'


def test_season_uses_the_long_form_if_there_is_no_short_one():
    check_season(1, 'short', 'Spring 2019')


def test_season_is_printed_by_name_where_the_month_is_a_number():
    # raised an AssertionError
    check_season(1, 'numeric', 'Spring 2019')
    check_season(1, 'numeric-leading-zeros', 'Spring 2019')


def test_season_given_as_text_is_printed_as_it_is():
    for form in ('long', 'short', 'numeric'):
        check_season('Spring', form, 'Spring 2019')
    check_season('Spring/Summer', 'long', 'Spring/Summer 2019')


def test_season_given_as_text_is_escaped():
    check_season('Spring & Summer', 'long', 'Spring &amp; Summer 2019',
                 output=formatter.html)


def test_month_is_preferred_to_a_season():
    result = cite(MONTH_YEAR.format(form='long'),
                  {'date-parts': [[2019, 5]], 'season': 'Spring'})
    assert result == 'May 2019', result
