# Importing the necessary modules for interacting with the operating system
import os
import platform


# Class to handle console operations
class Console:

    # Static method to clear the console screen
    @staticmethod
    def clear():
        system_name = platform.system().lower()
        if system_name == "windows":
            os.system('cls')
        else:
            os.system("clear")
