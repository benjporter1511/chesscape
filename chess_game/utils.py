from __future__ import annotations

from typing import TYPE_CHECKING, Optional, Tuple
from chess_game.game_types import Colour, DirectionFunction
from chess_game.position import Position

if TYPE_CHECKING:
    from chess_game.board import Board
    from chess_game.square import Square


CELL_SIZE = 100
BOARD_SIZE = CELL_SIZE * 8
PNG_SCALE_FACTOR = 0.45

def get_square_from_mouse(board: Board, mouse_x: int, mouse_y: int) -> Optional[Square]:
    col = mouse_x // board.cell_size
    row = mouse_y // board.cell_size
    return board.get_square(Position(col, row))


def collect_moves_in_direction(
    board: Board, 
    start_position: Position,
    colour: Colour,
    direction_func: DirectionFunction,
) -> list[Position]:
    positions = []
    for i in range(1, 8):
        next_position = direction_func(start_position, i)  # direction_func returns a new Position
        if not next_position.in_bounds():
            break
        if board.is_empty(next_position):
            positions.append(next_position)
        elif board.is_enemy(next_position, colour):
            positions.append(next_position)
            break
        else:  # blocked by friendly piece
            break
    return positions  