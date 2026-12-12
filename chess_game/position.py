from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Position:
    x: int
    y: int

    def __iter__(self):
        """Allows unpacking like row, col = position"""
        return iter((self.x, self.y))
    
    def in_bounds(self) -> bool:
        """Check if position is on a standard 8x8 board."""
        return 0 <= self.x < 8 and 0 <= self.y < 8
    
    # Straight directions (always relative to player facing "up")
    def forward(self, n: int = 1) -> Position:
        return Position(self.x, self.y - n)

    def backward(self, n: int = 1) -> Position:
        return Position(self.x, self.y + n)

    def left(self, n: int = 1) -> Position:
        return Position(self.x - n, self.y)

    def right(self, n: int = 1) -> Position:
        return Position(self.x + n, self.y)

    # Diagonals
    def up_left(self, n: int = 1) -> Position:
        return Position(self.x - n, self.y - n)

    def up_right(self, n: int = 1) -> Position:
        return Position(self.x + n, self.y - n)

    def down_left(self, n: int = 1) -> Position:
        return Position(self.x - n, self.y + n)

    def down_right(self, n: int = 1) -> Position:
        return Position(self.x + n, self.y + n)