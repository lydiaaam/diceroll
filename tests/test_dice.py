from diceroll.dice import Dice, CustomDice


def test_standard_dice_roll():
    dice = Dice(6)
    results = [dice.roll() for _ in range(100)]
    assert all(1 <= r <= 6 for r in results)
    assert set(results) == {1, 2, 3, 4, 5, 6}

def test_custom_dice_range():
    custom = CustomDice(2, 5)
    results = [custom.roll() for _ in range(60)]
    assert all(2 <= r <= 5 for r in results)
    # Should include max_val now
    assert set(results).issuperset({2, 3, 4, 5})

def test_custom_dice_invalid_range():
    try:
        CustomDice(7, 1)
        assert False, "Should have raised ValueError for invalid range"
    except ValueError:
        pass