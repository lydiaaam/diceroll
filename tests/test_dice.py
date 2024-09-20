import pytest
from diceroll.dice import Die, CustomDie
import string


def test_custom_die_single_face():
    die = CustomDie(['success'])
    assert die.roll() == 'success'
    assert die.all_faces() == ['success']


def test_custom_die_multiple_faces():
    faces = ['sword', 'shield', 'blank']
    die = CustomDie(faces)
    outcomes = set(die.roll() for _ in range(100))
    for face in faces:
        assert face in outcomes
    assert set(die.all_faces()) == set(faces)


def test_custom_die_invalid():
    with pytest.raises(ValueError):
        CustomDie([])


def test_repr():
    faces = list(string.ascii_lowercase[:3])
    die = CustomDie(faces)
    s = repr(die)
    assert 'CustomDie' in s and all(c in s for c in faces)