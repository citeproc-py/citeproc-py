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
  <macro name="date">{date}</macro>
  <citation disambiguate-add-year-suffix="true">
    <layout delimiter="; "><text macro="date"/></layout>
  </citation>
</style>
'''

YEAR = '<date variable="issued"><date-part name="year"/></date>'
MONTH_DAY = '''\
<date variable="issued">
  <date-part name="month" suffix=" "/>
  <date-part name="day"/>
</date>
'''
DAY_MONTH_YEAR = '''\
<date variable="issued">
  <date-part name="day" suffix=" "/>
  <date-part name="month" suffix=" "/>
  <date-part name="year"/>
</date>
'''
TEXT = '<date variable="issued" form="text"/>'

MONTHS = [[2021, 5], [2021, 6]]
DAYS = [[2021, 5, 1], [2021, 5, 4]]


def cite(date, date_parts, locale=None, items=1):
    style = CitationStylesStyle(BytesIO(STYLE.format(date=date).encode()),
                                locale=locale, validate=False)
    ids = [f'item-{number}' for number in range(items)]
    source = CiteProcJSON([{'id': id, 'type': 'book', 'title': id,
                            'issued': {'date-parts': date_parts}}
                           for id in ids])
    bibliography = CitationStylesBibliography(style, source, formatter.plain)
    citation = Citation([CitationItem(id) for id in ids])
    bibliography.register(citation)
    return str(bibliography.cite(citation, lambda item: None))


def check(date, date_parts, expected, **options):
    result = cite(date, date_parts, **options)
    assert result == expected, f'{result!r} != {expected!r}'


def test_shared_year_is_kept_when_only_the_year_is_printed():
    check(YEAR, MONTHS, '2021')
    check(YEAR, DAYS, '2021')


def test_range_of_days_without_the_year():
    # raised a TypeError for a date in a macro
    check(MONTH_DAY, DAYS, 'May 1–4')
    check(MONTH_DAY, [[2021, 5, 30], [2021, 6, 2]], 'May 30–June 2')


def test_equal_dates_are_printed_once():
    check(DAY_MONTH_YEAR, [[2021, 5, 1], [2021, 5, 1]], '1 May 2021')
    check(YEAR, [[2021], [2021]], '2021')


def test_affixes_next_to_the_dash_are_dropped():
    check(TEXT, DAYS, 'May 1–4, 2021')
    check(TEXT, [[2021, 5, 30], [2021, 6, 2]], 'May 30–June 2, 2021')
    check(TEXT, [[2021, 12, 30], [2022, 1, 2]],
          'December 30, 2021–January 2, 2022')


def test_shared_parts_stay_where_the_style_puts_them():
    check(TEXT, MONTHS, '2021年5–6月', locale='ja-JP')
    check(TEXT, DAYS, '2021年5月1–4日', locale='ja-JP')
    check(DAY_MONTH_YEAR, DAYS, '1–4 May 2021')


def test_era_shared_by_both_years_is_printed_once():
    check(YEAR, [[-1000], [-900]], '1000–900 BC')
    check(YEAR, [[100], [200]], '100–200 AD')


def test_different_eras_are_both_printed():
    check(YEAR, [[-100], [50]], '100 BC–50 AD')
    check(YEAR, [[900], [1200]], '900 AD–1200')


def test_dates_of_different_precision():
    check(TEXT, [[2021, 5], [2021, 6, 4]], 'May–June 4, 2021')
    check(TEXT, [[2021, 5], [2021, 5, 4]], 'May 2021')
    check(TEXT, [[2021], [2021, 5]], '2021')


def test_open_range():
    check(TEXT, [[2021, 5], [0]], 'May 2021–')


def test_year_suffix_follows_the_whole_range():
    check(YEAR, [[2003], [2005]], '2003–2005a; 2003–2005b', items=2)
    check(YEAR, MONTHS, '2021a; 2021b', items=2)
