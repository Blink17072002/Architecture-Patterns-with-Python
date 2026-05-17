from collections import namedtuple
from dataclasses import dataclass
from typing import NamedTuple

@dataclass(frozen=True)
class Name:
    first_name: str
    last_name: str


class Money(NamedTuple):
    currency: str
    value: int

Line = namedtuple('Line', ['sku', 'qty'])
print(Line.__doc__)

fiver = Money('gbp', 5)
tenner = Money('gbp', 10)



def test_equality():
    assert Money('gbp', 10) == Money('gbp', 10)
    assert Name('Harry', 'Percival') != Name('Bob', 'Gregory')
    assert Line('RED-CHAIR', 5) == Line('RED-CHAIR', 5)


def can_add_all_values_for_the_same_currency():
    assert fiver + fiver == tenner

def can_subtract_money_values():
    assert tenner - fiver == fiver

def test_name_equality():
    assert Name('Harry', 'Percival') != Name('Barry', 'Percival')



class Person:
    def __init__(self, name: Name):
        self.name = name

def test_barry_is_harry():
    harry = Person(Name('Harry', 'Percival'))
    barry = harry

    barry.name = Person(Name('Barry', 'Percival'))

    assert barry is harry and harry is barry