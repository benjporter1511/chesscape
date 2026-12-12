from __future__ import annotations

from typing import TYPE_CHECKING, List

import pygame
from chess_game.game_types import DirectionFunction, PieceType, Colour
from chess_game.piece import Piece
from chess_game.position import Position

if TYPE_CHECKING:
    from chess_game.board import Board
    from chess_game.square import Square
    
class King(Piece):
    def __init__(self, colour: Colour, player_piece: bool):
        super().__init__("king", colour, PieceType.KING, player_piece, value=0)
        self.load_sprite(
            "chess_game/data/sprites/chess_piece_2_white_king.png",
            "chess_game/data/sprites/chess_piece_2_black_king.png"
        )


    def get_moves(self, board: Board) -> List[Square]:
        positions: List[Position] = []
        current_position = self.square.position

        directions: List[DirectionFunction] = [
            lambda p, _: p.forward(),
            lambda p, _: p.backward(),
            lambda p, _: p.left(),
            lambda p, _: p.right(),
            lambda p, _: p.up_left(),
            lambda p, _: p.up_right(),
            lambda p, _: p.down_left(),
            lambda p, _: p.down_right(),
        ]

        for direction in directions:
            pos = direction(current_position, None)  # second arg ignored
            if pos.in_bounds() and (board.is_empty(pos) or board.is_enemy(pos, self.colour)):
                positions.append(pos)

        return self.positions_to_squares(board, positions)
