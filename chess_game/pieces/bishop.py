# from __future__ import annotations
from typing import TYPE_CHECKING, List

import pygame
from chess_game.game_types import DirectionFunction, PieceType, Colour
from chess_game.utils import collect_moves_in_direction
from chess_game.piece import Piece
from chess_game.position import Position

if TYPE_CHECKING:
    from chess_game.board import Board
    from chess_game.square import Square


class Bishop(Piece):
    def __init__(self, colour: Colour, player_piece: bool):
        super().__init__("bishop", colour, PieceType.BISHOP, player_piece, value=3)
        self.load_sprite(
            "chess_game/data/sprites/chess_piece_2_white_bishop.png",
            "chess_game/data/sprites/chess_piece_2_black_bishop.png"
        )


    def get_moves(self, board: "Board") -> List["Square"]:
        positions: List[Position] = []
        current_position = self.square.position

        directions: List[DirectionFunction] = [
            lambda p, i: p.up_left(i),
            lambda p, i: p.up_right(i),
            lambda p, i: p.down_left(i),
            lambda p, i: p.down_right(i),
        ]

        for direction in directions:
            positions.extend(collect_moves_in_direction(board, current_position, self.colour, direction))

        return self.positions_to_squares(board, positions)