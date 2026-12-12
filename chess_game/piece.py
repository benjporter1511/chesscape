from __future__ import annotations

from typing import TYPE_CHECKING, List, Optional

from pygame import Surface, Rect
import pygame

from chess_game.game_types import Colour, PieceType
from chess_game.position import Position
from chess_game.utils import CELL_SIZE, PNG_SCALE_FACTOR

if TYPE_CHECKING:
    from chess_game.board import Board
    from chess_game.square import Square

class Piece:
    def __init__(
        self, 
        name: str, 
        colour: Colour, 
        piece_type: PieceType,
        player_piece: bool, 
        value: int = 0,
        sprite_path: str | None = None,
        sprite: Surface | None = None
    ):
        self.name = name
        self.colour = colour
        self.piece_type = piece_type
        self.player_piece = player_piece
        self.value = value
        self._sprite_path = sprite_path
        self.sprite = sprite
        self.has_moved: bool = False
        self.square: Optional[Square] = None


    def get_moves(self, board: Board) -> List[Square]:
        """
        Gets all possible squares a piece of type X can move to
        """
        return NotImplementedError


    def positions_to_squares(self, board: Board, positions: List[Position]) -> List[Square]:
        squares: List[Square] = []
        for position in positions:
            if position.in_bounds():
                square = board.get_square(position)
                if square:
                    squares.append(square)
        return squares
    

    def load_sprite(self, white_path: str, black_path: str):
        path = white_path if self.colour == Colour.WHITE else black_path
        self.sprite = pygame.image.load(path)


    def draw(self, screen: Surface, rect: Rect):
        if self.sprite:
            sprite_scaled = pygame.transform.scale(
                self.sprite, (CELL_SIZE * PNG_SCALE_FACTOR, CELL_SIZE * PNG_SCALE_FACTOR)
            )
            sprite_rect = sprite_scaled.get_rect(center=rect.center)
            screen.blit(sprite_scaled, sprite_rect)