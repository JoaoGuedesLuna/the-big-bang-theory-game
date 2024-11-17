@echo off

:: Change to the script's directory to ensure relative paths are correct
cd /d %cd%

:: Navigate to the parent directory
cd /d ..

:: Run the Python application
python -m src.main.python.dev.guedes.thebigbangtheorygame.the_big_bang_theory_game_application