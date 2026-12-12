from collections.abc import Callable
from enum import Enum, auto

from chess_game.position import Position

DirectionFunction = Callable[[Position, int | None], Position]

class Colour(Enum):
    WHITE = (255, 255, 255)
    BLACK = (0, 0, 0)

class SquareColour(Enum):
    LIGHT = (220, 208, 194)
    DARK = (53, 53, 53)
    LIGHT_HIGHLIGHTED = (100, 249, 83)
    DARK_HIGHLIGHTED = (0, 228, 10)
   
class PieceType(Enum):
    PAWN = auto()
    ROOK = auto()
    KNIGHT = auto()
    BISHOP = auto()
    KING = auto()
    QUEEN = auto()