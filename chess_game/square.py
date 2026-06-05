from typing import Optional
import pygame
from chess_game.game_types import SquareColour
from chess_game.piece import Piece
from chess_game.position import Position


class Square:
    def __init__(self, size: int, position: Position):
        self.size = size
        self.position = position
        self.abs_x = self.position.x * size
        self.abs_y = self.position.y * size
        self.light = (self.position.x + self.position.y) % 2 == 0
        self.base_colour = SquareColour.LIGHT.value if self.light else SquareColour.DARK.value
        self.highlight_colour = SquareColour.LIGHT_HIGHLIGHTED.value if self.light else SquareColour.DARK_HIGHLIGHTED.value
        self.highlight = False
        self.piece: Optional[Piece] = None
        self.rect = pygame.Rect(self.abs_x, self.abs_y, self.size, self.size)

    def draw(self, screen: pygame.Surface):
        colour = self.highlight_colour if self.highlight else self.base_colour
        pygame.draw.rect(screen, colour, self.rect)

        if self.piece:
            self.piece.draw(screen, self.rect)