# Importing necessary classes for game logic and player model
from src.main.python.dev.guedes.thebigbangtheorygame.game.game_logic import GameLogic
from src.main.python.dev.guedes.thebigbangtheorygame.model.player import Player


# Class that represents the overall game flow and state
class Game:

    # Initialize the game state
    def __init__(self):
        self.is_running = False
        self.user_player = Player()
        self.machine_player = Player()

    # Start the game by initializing the game logic
    def start(self):
        GameLogic(self).start()
