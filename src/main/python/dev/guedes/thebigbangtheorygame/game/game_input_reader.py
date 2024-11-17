# Importing necessary modules for game options and rendering the game interface
from src.main.python.dev.guedes.thebigbangtheorygame.constant.game_options import GAME_OPTIONS
from src.main.python.dev.guedes.thebigbangtheorygame.game.game_renderer import GameRenderer


# Class responsible for reading user input and interacting with the game via the console
class GameInputReader:

    # Static method to read the user's chosen option during a dispute (game decision)
    @staticmethod
    def read_user_dispute_choice():
        GameRenderer.render_separator()

        while True:
            user_choice = input("🎮 Player: ").upper()

            if user_choice == "X" or user_choice in GAME_OPTIONS:
                return user_choice if user_choice == "X" else GAME_OPTIONS[user_choice]

            GameRenderer.render_invalid_option_warning_message()
            GameRenderer.render_separator()
