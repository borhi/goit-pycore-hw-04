import sys
from pathlib import Path

from colorama import Fore, Style

INDENT = "  "


def visualize_directory(path: Path, level: int = 0) -> None:
    """
    Recursively prints the directory structure with colored formatting.

    :param path: Path to the directory.
    :param level: Nesting level for indentation.
    """
    try:
        entries = sorted(path.iterdir(), key=lambda e: (e.is_file(), e.name.lower()))
    except PermissionError:
        print(f"{INDENT * level}{Fore.RED}[Access denied]{Style.RESET_ALL}")
        return
    except OSError:
        print(f"{INDENT * level}{Fore.RED}[I/O error]{Style.RESET_ALL}")
        return

    for entry in entries:
        prefix = INDENT * level
        if entry.is_dir():
            print(f"{prefix}{Fore.BLUE}{entry.name}/{Style.RESET_ALL}")
            visualize_directory(entry, level + 1)
        else:
            print(f"{prefix}{Fore.GREEN}{entry.name}{Style.RESET_ALL}")


def main():
    if len(sys.argv) < 2:
        print(f"{Fore.RED}Error: provide a directory path as an argument.{Style.RESET_ALL}")
        print(f"Usage: python main.py /path/to/directory")
        sys.exit(1)

    path = Path(sys.argv[1])

    if not path.exists():
        print(f"{Fore.RED}Error: path '{path}' does not exist.{Style.RESET_ALL}")
        sys.exit(1)

    if not path.is_dir():
        print(f"{Fore.RED}Error: '{path}' is not a directory.{Style.RESET_ALL}")
        sys.exit(1)

    print(f"{Fore.BLUE}{path.name}/{Style.RESET_ALL}")
    visualize_directory(path, level=1)


if __name__ == "__main__":
    main()
