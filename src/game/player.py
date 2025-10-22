"""Player model for Connect 4."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Player:
    """
    Represents a player in the game.

    Attributes:
        symbol: Visual representation (e.g., 'X', 'O')
        name: Player's display name
    """

    symbol: str
    name: str

    def __str__(self) -> str:
        """
        Return a user-friendly string representation.
        """

        return f"{self.symbol} {self.name}"
