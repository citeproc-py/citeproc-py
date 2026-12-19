
import json
import os

from . import formatter, types

DATA_PATH = os.path.join(os.path.abspath(os.path.dirname(__file__)), 'data')

SCHEMA_PATH = os.path.join(DATA_PATH, 'schema', 'schemas', 'styles', 'csl.rng')
STOP_WORDS_PATH = os.path.join(DATA_PATH, 'schema', 'schemas', 'styles',
                               'stop-words.json')
LOCALES_PATH = os.path.join(DATA_PATH, 'locales')
STYLES_PATH = os.path.join(DATA_PATH, 'styles')


NAMES = ['author', 'collection_editor', 'composer', 'container_author',
         'editor', 'editorial_director', 'illustrator', 'interviewer',
         'original_author', 'recipient', 'translator']

DATES = ['accessed', 'container', 'event_date', 'issued', 'original_date',
         'submitted']

NUMBERS = ['chapter_number', 'collection_number', 'edition', 'issue', 'number',
           'number_of_pages', 'number_of_volumes', 'volume']

VARIABLES = (['abstract', 'annote', 'archive', 'archive_location',
              'archive_place', 'authority', 'call_number', 'citation_label',
              'citation_number', 'collection_title', 'container_title',
              'container_title_short', 'dimensions', 'DOI', 'event',
              'event_place', 'first_reference_note_number', 'genre', 'ISBN',
              'ISSN', 'jurisdiction', 'keyword', 'language', 'locator',
              'medium', 'note', 'original_publisher',
              'original_publisher_place', 'original_title', 'page',
              'page_first', 'PMCID', 'PMID', 'publisher', 'publisher_place',
              'references', 'section', 'source', 'status', 'title',
              'title_short', 'URL', 'version', 'year_suffix'] +
             NAMES + DATES + NUMBERS)

with open(os.path.join(LOCALES_PATH, 'locales.json'),
          encoding='utf-8') as file:
    locales_json = json.load(file)
    PRIMARY_DIALECTS = locales_json['primary-dialects']
    LANGUAGE_NAMES = locales_json['language-names']

with open(STOP_WORDS_PATH, encoding='utf-8') as file:
    STOP_WORDS = json.load(file)['stop-words']


from . import _version
from .frontend import CitationStylesBibliography, CitationStylesStyle
from .source import Citation, CitationItem, Locator

__version__ = _version.get_versions()['version']
__all__ = [
    'Citation',
    'CitationItem',
    'CitationStylesBibliography',
    'CitationStylesStyle',
    'DATA_PATH',
    'DATES',
    'LANGUAGE_NAMES',
    'LOCALES_PATH',
    'Locator',
    'NAMES',
    'NUMBERS',
    'PRIMARY_DIALECTS',
    'SCHEMA_PATH',
    'STOP_WORDS',
    'STOP_WORDS_PATH',
    'STYLES_PATH',
    'VARIABLES',
    'formatter',
    'types',
]
