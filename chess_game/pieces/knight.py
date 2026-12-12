from __future__ import annotations

from typing import TYPE_CHECKING, List, Tuple

import pygame
from chess_game.game_types import DirectionFunction, PieceType, Colour
from chess_game.piece import Piece
from chess_game.position import Position

if TYPE_CHECKING:
    from chess_game.board import Board
    from chess_game.square import Square

class Knight(Piece):
    def __init__(self, colour: Colour, player_piece: bool):
        super().__init__("knight", colour, PieceType.KNIGHT, player_piece, value=3)
        self.load_sprite(
            "chess_game/data/sprites/chess_piece_2_white_knight.png",
            "chess_game/data/sprites/chess_piece_2_black_knight.png"
        )

    
    def get_moves(self, board: Board) -> List[Square]:
        positions: List[Position] = []
        current_position = self.square.position

        directions: List[DirectionFunction] = [
            lambda p, _: p.forward().right(2),
            lambda p, _: p.forward().left(2),
            lambda p, _: p.backward().right(2),
            lambda p, _: p.backward().left(2),
            lambda p, _: p.forward(2).right(),
            lambda p, _: p.forward(2).left(),
            lambda p, _: p.backward(2).right(),
            lambda p, _: p.backward(2).left(),
        ]

        for direction in directions:
            position = direction(current_position, None)
            if position.in_bounds() and (board.is_empty(position) or board.is_enemy(position, self.colour)):
                positions.append(position)

        return self.positions_to_squares(board, positions)