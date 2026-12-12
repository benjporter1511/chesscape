from typing import List
from chess_game.game_types import PieceType
from chess_game.piece import Piece

class PieceSet:
    def __init__(self):
        self.pieces: List[Piece] = []

    def add_piece(self, piece: Piece):
        self.pieces.append(piece)

    def remove_piece(self, piece: Piece):
        self.pieces.remove(piece)

    def count_type(self, piece_type: PieceType) -> int:
        return sum(1 for p in self.pieces if p.piece_type == piece_type)

    def validate_set(self) -> bool:
        counts = {ptype: self.count_type(ptype) for ptype in PieceType}
        return (
            counts[PieceType.PAWN] == 8 and
            counts[PieceType.ROOK] == 2 and
            counts[PieceType.KNIGHT] == 2 and
            counts[PieceType.BISHOP] == 2 and
            counts[PieceType.KING] == 1 and
            counts[PieceType.QUEEN] == 1
        )

    def get_pieces_by_type(self, piece_type: PieceType) -> List[Piece]:
        return [p for p in self.pieces if p.piece_type == piece_type]

    def all_pieces(self) -> List[Piece]:
        return self.pieces
