# Importing necessary classes
from time import sleep
from src.main.python.dev.guedes.thebigbangtheorygame.constant.game_options import GAME_OPTIONS_INFO, \
    GAME_DISPUTE_RESULTS
from src.main.python.dev.guedes.thebigbangtheorygame.constant.game_rules import GAME_RULES_INFO
from src.main.python.dev.guedes.thebigbangtheorygame.constant.game_settings import GAME_WIDTH
from src.main.python.dev.guedes.thebigbangtheorygame.io.console import Console
from src.main.python.dev.guedes.thebigbangtheorygame.util.text_formatter import TextFormatter


# Class responsible for rendering the game's user interface (UI) and displaying information
class GameRenderer:

    # Render the game rules menu
    @staticmethod
    def render_rules_menu():
        GameRenderer._render_header("GAME RULES")
        GameRenderer._render_centered_list(GAME_RULES_INFO)

        GameRenderer.render_separator()
        GameRenderer._render_centered_text("[press ENTER]")
        GameRenderer.render_separator()

        GameRenderer._render_menu_end_line()
        input()

    # Render the dispute menu where a round of the game is played
    @staticmethod
    def render_dispute_menu(user_player, machine_player, dispute_method):
        GameRenderer._render_header()
        GameRenderer._render_scoreboard(user_player.score, machine_player.score)
        GameRenderer._render_centered_list(GAME_OPTIONS_INFO)

        dispute_result = dispute_method()
        if dispute_result is not None:
            GameRenderer._render_centered_text(GAME_DISPUTE_RESULTS[dispute_result])
            GameRenderer.render_separator()
            input("<press ENTER>")

    # Render the machine's choice during the dispute
    @staticmethod
    def render_machine_dispute_option(machine_option):
        GameRenderer.render_separator()
        print(f'🤖 Machine: {machine_option}')
        GameRenderer.render_separator()

    # Render the farewell menu when the game ends
    @staticmethod
    def render_farewell_menu():
        GameRenderer._render_header()
        print(f'\n\n\n\n\n\n\n{"See you later 👋".center(GAME_WIDTH)}\n\n\n\n\n\n\n\n')
        GameRenderer._render_menu_end_line()
        sleep(1.5)

    # Render a separator line of dashes of width defined by GAME_WIDTH
    @staticmethod
    def render_separator():
        print('-' * GAME_WIDTH)

    # Render a warning message for invalid options
    @staticmethod
    def render_invalid_option_warning_message():
        print(f'{"❌ Invalid Option ❌".ljust(GAME_WIDTH)}')

    # Helper method to render the header with optional title
    @staticmethod
    def _render_header(title=None):
        Console.clear()
        header = f'🌌🪐🌍 {TextFormatter.format("THE BIG BANG THEORY GAME", styles=["bold"])} 🌍🪐🌌'
        if title:
            print(f'{header}\n\n{title.center(GAME_WIDTH)}\n')
        else:
            print(f'{header}\n')

    # Render the end of menu line
    @staticmethod
    def _render_menu_end_line():
        print('\n🌌🪐🌍🌌🪐🌍🌌🪐🌍🌌🪐🌍🌌🪐🌍🌌🪐🌍🌌')

    # Render a text centered within the game width
    @staticmethod
    def _render_centered_text(text):
        print(f'{text.center(GAME_WIDTH)}')

    # Render a list of text items, each centered
    @staticmethod
    def _render_centered_list(any_list):
        for line in any_list:
            GameRenderer._render_centered_text(line)
        print()

    # Render the scoreboard showing the current scores of the user and machine
    @staticmethod
    def _render_scoreboard(user_score, machine_score):
        GameRenderer.render_separator()
        print(f'🎮: {str(user_score).ljust(3)} | 🤖: {str(machine_score).ljust(3)}'.center(GAME_WIDTH))
        GameRenderer.render_separator()
        print()
