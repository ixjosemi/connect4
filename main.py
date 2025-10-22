"""
Connect 4 - Main game entry point.
Made by Jose Miguel Hernández García (josemihdezgarcia@gmail.com)
"""

from src.game.board import Board
from src.game.game_logic import GameLogic
from src.game.player import Player
from src.ui.console_ui import ConsoleUI
import config


def play_game(ui: ConsoleUI, players: list[Player]) -> None:
    """
    Play a single game.

    Args:
        ui: Console UI instance
        players: List of players
    """

    # Initialize game components
    board = Board(rows=config.ROWS, cols=config.COLS)
    game_logic = GameLogic(board=board, win_length=config.WIN_LENGTH)

    # Game state
    current_player_index = 0
    game_over = False

    # Main game loop
    while not game_over:
        current_player = players[current_player_index]

        # Display current board state
        ui.render_board(board)

        # Get player's move
        col = ui.get_player_move(board, current_player)

        # Execute move (drop piece with gravity)
        row = board.drop_piece(col, current_player)

        # This should never happen due to validation, but just in case
        if row is None:
            print("❌ Unexpected error: column full")
            continue

        # Clear screen for clean display
        ui.clear_screen()
        ui.show_welcome()

        # Check for winner
        if game_logic.check_winner(row, col):
            ui.render_board(board)
            ui.show_winner(current_player)
            game_over = True
            break

        # Check for tie
        if game_logic.is_tie():
            ui.render_board(board)
            ui.show_tie()
            game_over = True
            break

        # Switch to next player (supports 2+ players!)
        current_player_index = (current_player_index + 1) % len(players)


def main() -> None:
    """Main entry point with replay functionality."""
    # Validate configuration
    if config.ROWS <= 0 or config.COLS <= 0:
        print("❌ Error: Board dimensions must be positive numbers.")
        exit(1)

    if config.WIN_LENGTH <= 0:
        print("❌ Error: WIN_LENGTH must be a positive number.")
        exit(1)

    if config.WIN_LENGTH > max(config.ROWS, config.COLS):
        print(
            f"❌ Error: WIN_LENGTH ({config.WIN_LENGTH}) cannot be greater than max board dimension ({max(config.ROWS, config.COLS)})."
        )
        exit(1)

    if len(config.PLAYER_SYMBOLS) < 2:
        print("❌ Error: At least 2 players are required.")
        exit(1)

    # Initialize UI
    ui = ConsoleUI()

    # Initialize players from config
    players = [Player(symbol=symbol, name=name) for symbol, name in config.PLAYER_SYMBOLS]

    # Replay loop
    play_again = True
    while play_again:
        ui.clear_screen()
        ui.show_welcome()

        # Play one game
        play_game(ui, players)

        # Ask if they want to play again
        play_again = ui.ask_play_again()

    # Goodbye message
    print("\n👋 Thanks for playing! Goodbye!\n")


if __name__ == "__main__":
    main()
