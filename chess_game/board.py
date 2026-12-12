from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

from pygame import Surface
from chess_game.pieces.bishop import Bishop
from chess_game.pieces.king import King
from chess_game.pieces.knight import Knight
from chess_game.pieces.pawn import Pawn
from chess_game.pieces.queen import Queen
from chess_game.pieces.rook import Rook
from chess_game.square import Square
from chess_game.utils import BOARD_SIZE
from chess_game.game_types import Colour
from chess_game.position import Position
from chess_game.piece import Piece

BoardPieces = dict[Position, Optional[Piece]]

@dataclass
class Move:
    from_pos: Position
    to_pos: Position
    piece_moved: Piece
    piece_captured: Optional[Piece] = None

class Board:
    def __init__(self, size: int = BOARD_SIZE):
        self.size = size
        self.cell_size = size // 8
        self.turn: Colour = Colour.WHITE
        self.squares: dict[Position, Square] = {
            Position(x, y): Square(self.cell_size, Position(x, y))
            for x in range(8)
            for y in range(8)
        }
        self.move_history: dict[int, Move] = {}
        self.move_count: int = 0

    def get_square(self, pos: Position) -> Square | None:
        return self.squares.get(pos, None)
    
    def get_piece(self, pos: Position) -> Optional[Piece]:
        square = self.squares.get(pos, None)
        return square.piece if square else None
    
    def place_piece(self, piece: Piece, position: Position):
        square = self.squares[position]
        square.piece = piece
        piece.square = square

    def is_empty(self, position: Position) -> bool:
        square = self.get_square(position)
        return square is not None and square.piece is None
    
    def switch_turn(self):
        self.turn = Colour.BLACK if self.turn == Colour.WHITE else Colour.WHITE
    
    def is_enemy(self, position: Position, colour: Colour) -> bool:
        piece = self.get_piece(position)
        return piece is not None and piece.colour != colour

    def move_piece(self, from_pos: Position, to_pos: Position) -> bool:
        """
        Move a piece from one position to another.
        Returns True if the move was successful, False otherwise.
        """
        from_square = self.get_square(from_pos)
        to_square = self.get_square(to_pos)

        if from_square is None or to_square is None:
            # some log here eventually
            return False
        
        if from_square.piece is None:
            return False
        
        piece = from_square.piece
        
        # Remove piece from old square
        from_square.piece = None
        piece.square = None

        captured_piece = None
        if to_square.piece is not None:
            # Capture the piece
            captured_piece = to_square.piece
            captured_piece.square = None  # Remove captured piece from board
        
        # Place piece on new square
        to_square.piece = piece
        piece.square = to_square
        piece.has_moved = True

        move = Move(
            from_pos=from_pos,
            to_pos=to_pos,
            piece_moved=piece,
            piece_captured=captured_piece, # pretty sure this is wrong
        )
        self.record_move(move)
        
        self.switch_turn()
        print("moves recorded:", self.move_history)
        
        return True
    
    def record_move(self, move: Move):
        self.move_count += 1
        self.move_history[self.move_count] = move

    def draw(self, screen: Surface):
        for square in self.squares.values():
            square.draw(screen)
    
    def setup_standard_board(self):
        # Pawns
        for x in range(8):
            self.place_piece(Pawn(Colour.WHITE, player_piece=True), Position(x, 6))
            self.place_piece(Pawn(Colour.BLACK, player_piece=False), Position(x, 1))

        # Rooks
        self.place_piece(Rook(Colour.WHITE, player_piece=True), Position(0, 7))
        self.place_piece(Rook(Colour.WHITE, player_piece=True), Position(7, 7))
        self.place_piece(Rook(Colour.BLACK, player_piece=False), Position(0, 0))
        self.place_piece(Rook(Colour.BLACK, player_piece=False), Position(7, 0))

        # Knights
        self.place_piece(Knight(Colour.WHITE, player_piece=True), Position(1, 7))
        self.place_piece(Knight(Colour.WHITE, player_piece=True), Position(6, 7))
        self.place_piece(Knight(Colour.BLACK, player_piece=False), Position(1, 0))
        self.place_piece(Knight(Colour.BLACK, player_piece=False), Position(6, 0))

        # Bishops
        self.place_piece(Bishop(Colour.WHITE, player_piece=True), Position(2, 7))
        self.place_piece(Bishop(Colour.WHITE, player_piece=True), Position(5, 7))
        self.place_piece(Bishop(Colour.BLACK, player_piece=False), Position(2, 0))
        self.place_piece(Bishop(Colour.BLACK, player_piece=False), Position(5, 0))

        # Queens
        self.place_piece(Queen(Colour.WHITE, player_piece=True), Position(3, 7))
        self.place_piece(Queen(Colour.BLACK, player_piece=False), Position(3, 0))

        # Kings
        self.place_piece(King(Colour.WHITE, player_piece=True), Position(4, 7))
        self.place_piece(King(Colour.BLACK, player_piece=False), Position(4, 0))
