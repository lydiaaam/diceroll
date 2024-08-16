class DiceError(Exception):
    """Base exception for dice errors."""
    pass


class InvalidDiceSpecification(DiceError):
    """Raised when a dice specification is invalid."""
    pass


class PoolError(Exception):
    """Base exception for dice pool errors."""
    pass


class InvalidPoolSpecification(PoolError):
    """Raised when a dice pool specification is invalid."""
    pass
