"""
Colored output helper functions.

Colorama is optional. If it is not installed, this file uses empty strings for
colors so the rest of the program can still run normally.
"""

try:
    from colorama import Fore, Style, init

    init(autoreset=True)
except ImportError:
    # If Colorama is missing, use empty strings so print statements still work.
    class Fore:
        GREEN = ""
        RED = ""
        YELLOW = ""
        CYAN = ""
        MAGENTA = ""

    class Style:
        RESET_ALL = ""


def print_success(message):
    """Print a success message in green."""
    print(Fore.GREEN + message + Style.RESET_ALL)


def print_error(message):
    """Print an error message in red."""
    print(Fore.RED + message + Style.RESET_ALL)


def print_warning(message):
    """Print a warning message in yellow."""
    print(Fore.YELLOW + message + Style.RESET_ALL)


def print_heading(message):
    """Print a section heading in cyan."""
    print(Fore.CYAN + "\n" + message + Style.RESET_ALL)
