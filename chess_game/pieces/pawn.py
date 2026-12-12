from __future__ import annotations

from typing import TYPE_CHECKING, List

import pygame
from chess_game.game_types import Colour, PieceType
from chess_game.position import Position
from chess_game.piece import Piece

if TYPE_CHECKING:
    from chess_game.board import Board
    from chess_game.square import Square

class Pawn(Piece):
    def __init__(self, colour: Colour, player_piece: bool):
        super().__init__("pawn", colour, PieceType.PAWN, player_piece, value=1)
        self.load_sprite(
            "chess_game/data/sprites/chess_piece_2_white_pawn.png",
            "chess_game/data/sprites/chess_piece_2_black_pawn.png"
        )

    def get_moves(self, board: Board) -> List[Square]:
        positions: List[Position] = []
        current_position = self.square.position

        if self.player_piece:
            # piece can move from bottom to top of board, and 2 if it hasn't moved yet
            one_ahead = current_position.forward()
            two_ahead = current_position.forward(2)
            diagonal_left = current_position.up_left()
            diagonal_right = current_position.up_right()

        else:
            # piece can move from top to bottom (enemy piece)
            one_ahead = current_position.backward()
            two_ahead = current_position.backward(2)
            diagonal_left = current_position.down_right()
            diagonal_right = current_position.down_left()

        if board.is_empty(one_ahead):
            positions.append(one_ahead)
            if not self.has_moved and board.is_empty(two_ahead):
                positions.append(two_ahead)
            
        for diagonal_position in [diagonal_left, diagonal_right]:
            if diagonal_position.in_bounds() and board.is_enemy(diagonal_position, self.colour):
                positions.append(diagonal_position)

        return self.positions_to_squares(board, positions)