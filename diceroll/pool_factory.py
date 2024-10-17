from diceroll.dice import Dice
from diceroll.pool import Pool

class PoolFactory:
    @staticmethod
    def build_pool(dice_specs):
        pool = Pool()
        if not dice_specs:
            # No dice to build, return an empty Pool
            return pool
        for spec in dice_specs:
            if isinstance(spec, Dice):
                pool.add_die(spec)
            elif isinstance(spec, dict):
                pool.add_die(Dice(**spec))
            else:
                raise ValueError("Invalid dice specification: {}".format(spec))
        return pool
