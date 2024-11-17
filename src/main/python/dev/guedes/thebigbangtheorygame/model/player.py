# Importing constant related to game rules and options
from src.main.python.dev.guedes.thebigbangtheorygame.constant.game_rules import GAME_RULES


# Class to represent a player in the game
class Player:

    # Constructor to initialize player's score
    def __init__(self):
        self.score = 0

    # Method to resolve the dispute between the player and the opponent.
    # Returns 1 in case of a win, 0 in case of a draw or -1 in case of a loss.
    def dispute(self, player_option, opponent_option, opponent_player):
        self._validate_option(player_option)
        self._validate_option(opponent_option)

        if player_option == opponent_option:
            return 0

        if opponent_option in GAME_RULES[player_option]:
            self.score += 1
            return 1

        opponent_player.score += 1
        return -1

    # Helper method to validate if the option chosen is valid based on the game rules
    def _validate_option(self, option):
        if option not in GAME_RULES:
            raise ValueError("Invalid game option.")
