"""Quick test script to verify game logic."""

import sys
from pathlib import Path

# Add parent directory to path to import src modules
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.game.board import Board
from src.game.game_logic import GameLogic
from src.game.player import Player


def test_horizontal_win():
    """Test horizontal win detection."""
    board = Board(6, 7)
    logic = GameLogic(board, 4)
    player = Player("X", "Test")

    # Place 4 pieces horizontally
    for col in range(4):
        board.drop_piece(col, player)

    # Check if last piece (col 3) triggers win
    assert logic.check_winner(5, 3), "Horizontal win not detected!"
    print("✅ Horizontal win detection works")


def test_vertical_win():
    """Test vertical win detection."""
    board = Board(6, 7)
    logic = GameLogic(board, 4)
    player = Player("O", "Test")

    # Place 4 pieces vertically in same column
    for _ in range(4):
        board.drop_piece(0, player)

    # Check if last piece triggers win
    assert logic.check_winner(2, 0), "Vertical win not detected!"
    print("✅ Vertical win detection works")


def test_diagonal_win():
    """Test diagonal win detection."""
    board = Board(6, 7)
    logic = GameLogic(board, 4)
    p1 = Player("X", "P1")
    p2 = Player("O", "P2")

    # Create diagonal: /
    # Column 0: p2, p2, p2, p1
    # Column 1: p2, p2, p1
    # Column 2: p2, p1
    # Column 3: p1
    board.drop_piece(0, p2)
    board.drop_piece(0, p2)
    board.drop_piece(0, p2)
    board.drop_piece(0, p1)  # Row 2

    board.drop_piece(1, p2)
    board.drop_piece(1, p2)
    board.drop_piece(1, p1)  # Row 3

    board.drop_piece(2, p2)
    board.drop_piece(2, p1)  # Row 4

    board.drop_piece(3, p1)  # Row 5

    # Check diagonal win
    assert logic.check_winner(5, 3), "Diagonal win not detected!"
    print("✅ Diagonal win detection works")


def test_gravity():
    """Test that pieces fall correctly."""
    board = Board(6, 7)
    player = Player("X", "Test")

    row = board.drop_piece(0, player)
    assert row == 5, "Piece didn't fall to bottom!"

    row = board.drop_piece(0, player)
    assert row == 4, "Piece didn't stack correctly!"

    print("✅ Gravity works correctly")


def test_full_column():
    """Test full column detection."""
    board = Board(6, 7)
    player = Player("X", "Test")

    # Fill column
    for _ in range(6):
        board.drop_piece(0, player)

    assert board.is_column_full(0), "Full column not detected!"
    assert board.drop_piece(0, player) is None, "Piece added to full column!"
    print("✅ Full column detection works")


if __name__ == "__main__":
    print("Running game logic tests...\n")
    test_gravity()
    test_horizontal_win()
    test_vertical_win()
    test_diagonal_win()
    test_full_column()
    print("\n🎉 All tests passed!")
