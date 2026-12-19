from citeproc.model import TextCased
from citeproc.string import NoCase, String


class _TextCased(TextCased):
    def get(self, name, default=None):
        return {'text-case': 'title'}.get(name, default)


def title_case(text):
    return str(_TextCased().case(String(text), 'en'))


def test_stop_words_from_schema():
    assert title_case('waves through the earth') == 'Waves through the Earth'
    assert title_case('rocks under pressure') == 'Rocks under Pressure'


def test_first_and_last_word_are_capitalized():
    assert title_case('the world we live in') == 'The World We Live In'
    assert title_case('one thing: the other') == 'One Thing: The Other'


def test_stop_words_of_several_words():
    assert title_case('the gospel according to mark') == 'The Gospel according to Mark'
    assert title_case('according to mark') == 'According to Mark'


def test_elided_stop_word():
    assert title_case("se una notte d'inverno un viaggiatore") == "Se Una Notte d'inverno Un Viaggiatore"
    assert title_case('notte d\N{RIGHT SINGLE QUOTATION MARK}inverno un') == (
        'Notte d\N{RIGHT SINGLE QUOTATION MARK}inverno Un')
    assert title_case("d'inverno un viaggiatore") == "D'inverno Un Viaggiatore"


def test_hyphenated_words():
    assert title_case('rocks under in-situ conditions') == 'Rocks under In-Situ Conditions'
    assert title_case('out-of-fashion initiatives') == 'Out-of-Fashion Initiatives'
    assert title_case('form 07-x') == 'Form 07-x'
    assert title_case('the DNA-based iPad-only test') == 'The DNA-Based iPad-Only Test'


def test_nocase_is_kept():
    assert str(_TextCased().case(NoCase('in-situ'), 'en')) == 'in-situ'
