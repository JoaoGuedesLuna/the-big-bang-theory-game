# Importing necessary classes
from random import randint
from src.main.python.dev.guedes.thebigbangtheorygame.constant.game_options import GAME_OPTIONS
from src.main.python.dev.guedes.thebigbangtheorygame.game.game_input_reader import GameInputReader
from src.main.python.dev.guedes.thebigbangtheorygame.game.game_renderer import GameRenderer


# Class responsible for the main game logic and handling game flow
class GameLogic:

    # Initialize the game logic with the game instance
    def __init__(self, game_instance):
        self.game_instance = game_instance

    # Start the game running the game loop
    def start(self):
        self.game_instance.is_running = True
        GameRenderer.render_rules_menu()

        while self.game_instance.is_running:
            self._play_round()

        GameRenderer.render_farewell_menu()

    # Handle playing a single round of the game
    def _play_round(self):
        GameRenderer.render_dispute_menu(
            self.game_instance.user_player,
            self.game_instance.machine_player,
            self._dispute
        )

    # Resolve the dispute between user and machine
    def _dispute(self):
        user_choice = GameInputReader.read_user_dispute_choice()
        if user_choice == 'X':
            self.game_instance.is_running = False
            return

        machine_option = self._get_machine_option()
        GameRenderer.render_machine_dispute_option(machine_option)

        machine_choice = GAME_OPTIONS[machine_option]

        result = self.game_instance.user_player.dispute(user_choice, machine_choice, self.game_instance.machine_player)
        return result

    # Generate a random choice for the machine using the available game options
    def _get_machine_option(self):
        return str(randint(1, len(GAME_OPTIONS)))
