import subprocess
from colorama import Fore
import os

while True:
    path = os.getcwd()
    user_input = input(f'[{path}]$ ').strip().lower()
    if user_input in ['q', 'quit', 'exit', 'e']:
        break
    if not user_input:
        continue
    args = user_input.split()
    try:
        if args[0] == 'cd':
            os.chdir(args[1])
        result = subprocess.run(args)
        if result.returncode != 0:
            print(Fore.YELLOW + f'exit code: {result.returncode}' + Fore.RESET)
    except Exception as e:
        print(Fore.RED + str(e) + Fore.RESET)

print(Fore.BLUE + 'Thanks for using this shell!' + Fore.RESET)