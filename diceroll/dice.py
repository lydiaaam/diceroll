from .utils import format_dice_result

class Dice:
    def __init__(self, sides=6):
        self.sides = sides

    def roll(self, num=1, modifiers=None):
        import random
        rolls = [random.randint(1, self.sides) for _ in range(num)]
        total = sum(rolls)
        detail_mods = []
        if modifiers:
            for mod in modifiers:
                total += mod['value']
                detail_mods.append(mod)
        result = {
            'rolls': rolls,
            'modifiers': detail_mods,
            'total': total
        }
        return result

    def roll_pretty(self, num=1, modifiers=None):
        result = self.roll(num, modifiers)
        return format_dice_result(result)
