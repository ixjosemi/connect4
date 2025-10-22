"""Console UI for Connect 4."""

import os
from typing import Optional
from src.game.board import Board
from src.game.player import Player
import config


class ConsoleUI:
    """Handles all console input/output for the game."""

    @staticmethod
    def clear_screen() -> None:
        """
        Clear the console screen.
        """
        os.system("clear" if os.name == "posix" else "cls")

    @staticmethod
    def render_board(board: Board) -> None:
        """
        Display the board in a visually appealing way.

        Args:
            board: The game board to render
        """
        # Column numbers header
        print("\n ", end="")
        for col in range(board.cols):
            print(f"  {col + 1} ", end="")
        print()

        # Top border
        print(" +" + "---+" * board.cols)

        # Board rows
        for row in range(board.rows):
            print(" |", end="")
            for col in range(board.cols):
                cell = board.get_cell(row, col)
                symbol = cell.symbol if cell else config.EMPTY_CELL
                print(f" {symbol} |", end="")
            print()

            # Bottom border after each row
            print(" +" + "---+" * board.cols)

        print()

    @staticmethod
    def get_player_move(board: Board, player: Player) -> int:
        """
        Get a valid column choice from the player.

        Handles all input validation and error messages.

        Args:
            board: The game board
            player: Current player

        Returns:
            Valid column index (0-based)
        """
        while True:
            try:
                # Display whose turn it is with clear formatting
                prompt = (
                    f"Turn of {player.symbol} ({player.name}) - Choose column (1-{board.cols}): "
                )
                user_input = input(prompt).strip()

                # Convert to integer
                col_number = int(user_input)

                # Validate range (1-indexed for user, convert to 0-indexed)
                if col_number < 1 or col_number > board.cols:
                    print(f"❌ The column must be between 1 and {board.cols}.")
                    continue

                col_index = col_number - 1

                # Check if column is full
                if board.is_column_full(col_index):
                    print("❌ That column is full, choose another.")
                    continue

                return col_index

            except ValueError:
                print("❌ Please enter a valid number.")
            except (KeyboardInterrupt, EOFError):
                print("\n\nGame cancelled by the user.")
                exit(0)

    @staticmethod
    def show_winner(player: Player) -> None:
        """
        Display the winner announcement.

        Args:
            player: The winning player
        """
        print("=" * 50)
        print(f"{player.name} has won! ".center(50))
        print("=" * 50)

    @staticmethod
    def show_tie() -> None:
        """Display a tie game message."""
        print("=" * 50)
        print("It's a tie! The board is full.".center(50))
        print("=" * 50)

    @staticmethod
    def show_welcome() -> None:
        """Display welcome message and game info."""
        print("\n" + "=" * 50)
        print("CONNECT 4".center(50))
        print("=" * 50)
        print(f"Board: {config.ROWS}x{config.COLS}")
        print(f"Objective: Connect {config.WIN_LENGTH} pieces in a row")
        print(f"Players: {len(config.PLAYER_SYMBOLS)}")
        print("=" * 50 + "\n")

    @staticmethod
    def ask_play_again() -> bool:
        """Ask if players want to play again.

        Returns:
            True if players want to play again, False otherwise
        """
        while True:
            try:
                response = input("\nPlay again? (y/n): ").strip().lower()
                if response in ["y", "yes", "s", "si", "sí"]:
                    return True
                elif response in ["n", "no"]:
                    return False
                else:
                    print("Please enter 'y' for yes or 'n' for no.")
            except (KeyboardInterrupt, EOFError):
                print("\n\nGoodbye!")
                return False
