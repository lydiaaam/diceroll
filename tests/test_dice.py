from diceroll.dice import Die, DiceSet

def test_diceset_roll():
    d6_1 = Die(6)
    d6_2 = Die(6)
    diceset = DiceSet([d6_1, d6_2])
    results = diceset.roll()
    assert len(results) == 2
    for r in results:
        assert 1 <= r <= 6

def test_diceset_roll_with_custom_faces():
    faces = ['A', 'B', 'C']
    die = Die(3, custom_faces=faces)
    diceset = DiceSet([die, Die(4)])
    results = diceset.roll()
    assert len(results) == 2
    assert results[0] in faces
    assert 1 <= results[1] <= 4

def test_diceset_roll_with_summary():
    dices = [Die(6) for _ in range(3)]
    set3 = DiceSet(dices)
    summary = set3.roll_with_summary()
    assert 'results' in summary
    assert 'total' in summary
    assert len(summary['results']) == 3
    for value in summary['results']:
        assert 1 <= value <= 6
    assert 3 <= summary['total'] <= 18