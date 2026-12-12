
from chess_game.game_types import PieceType
from chess_game.piece import Piece


class PieceInventory:
    """Holds all unlocked pieces, colour agnostic."""

    def __init__(self):
        self.unlocked_pieces: list[Piece] = []
        self.locked_pieces: list[Piece] = []

    def unlock_piece(self, piece: Piece):
        """Add a new unlocked piece."""
        self.unlocked_pieces.append(piece)
        self.locked_pieces.remove(piece)

    def get_unlocked_by_type(self, piece_type: PieceType) -> list[Piece]:
        """Return all unlocked pieces of a given type."""
        return [p for p in self.unlocked_pieces if p.piece_type == piece_type]

    def all_unlocked_pieces(self) -> list[Piece]:
        return self.unlocked_pieces
    
    def is_piece_unlocked(self, piece: Piece) -> bool:
        return piece in self.unlocked_pieces