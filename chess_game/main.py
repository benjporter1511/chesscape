from __future__ import annotations

import pygame

from chess_game.board import Board
from chess_game.game_types import Colour
from chess_game.square import Square
from chess_game.utils import BOARD_SIZE, get_square_from_mouse

pygame.init()
screen = pygame.display.set_mode((BOARD_SIZE, BOARD_SIZE))
pygame.display.set_caption("Chess Board Prototype")
font = pygame.font.Font(None, 36)

board = Board()
board.setup_standard_board()

selected_piece = None
highlighted_squares: list[Square] = []

running = True
while running:
    mouse_x, mouse_y = pygame.mouse.get_pos()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.MOUSEBUTTONDOWN:
            clicked_square = get_square_from_mouse(board, mouse_x, mouse_y)
            if clicked_square is None:
                continue

            if selected_piece is None:
                # No piece selected - try to select one
                if clicked_square.piece is not None and clicked_square.piece.colour == board.turn:
                    selected_piece = clicked_square.piece
                    highlighted_squares = selected_piece.get_moves(board)
                    for sq in highlighted_squares:
                        sq.highlight = True
            else:
                # Piece already selected - try to move or select different piece
                if clicked_square in highlighted_squares:
                    # Valid move - execute it
                    from_pos = selected_piece.square.position
                    to_pos = clicked_square.position
                    board.move_piece(from_pos, to_pos)
                    
                    # Clear selection and highlights
                    for sq in highlighted_squares:
                        sq.highlight = False
                    highlighted_squares = []
                    selected_piece = None
                    
                elif clicked_square.piece is not None and clicked_square.piece.colour == board.turn:
                    # Selecting a different piece of the same color
                    # Clear old highlights
                    for sq in highlighted_squares:
                        sq.highlight = False
                    
                    # Select new piece
                    selected_piece = clicked_square.piece
                    highlighted_squares = selected_piece.get_moves(board)
                    for sq in highlighted_squares:
                        sq.highlight = True
                else:
                    # Clicking on invalid square or enemy piece - clear selection
                    for sq in highlighted_squares:
                        sq.highlight = False
                    highlighted_squares = []
                    selected_piece = None

    board.draw(screen)
    
    # Draw turn indicator
    turn_text = "White's Turn" if board.turn == Colour.WHITE else "Black's Turn"
    text_color = (255, 255, 255) if board.turn == Colour.WHITE else (0, 0, 0)
    text_surface = font.render(turn_text, True, text_color)
    screen.blit(text_surface, (10, 10))
    
    pygame.display.flip()

pygame.quit()
