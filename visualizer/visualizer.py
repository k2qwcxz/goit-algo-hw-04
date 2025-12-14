import sys
from pathlib import Path
import colorama
from colorama import Fore, Style, init                          

init(autoreset=True)

def show_tree(path: Path, level=0):
    indent = " " * level 
    for item in path.iterdir():
        if item.is_dir():
            print(f"{indent}{colorama.Fore.BLUE}{item.name}/")
            show_tree(item, level + 1)
        else:
            print(f"{indent}{colorama.Fore.GREEN}{item.name}")

def main():
    if len (sys.argv) !=2:
        print("шо дибіл? вкажи шлях до директорії")
        return
    path = Path(sys.argv[1])
    if not path.exists():
        print("шо дибіл? такого шляху не існує")
        return
    if not path.is_dir():
        print("шо дибіл? це не папка")
        return
    show_tree(path)
if __name__ == "__main__":
    main()
     