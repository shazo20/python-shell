import subprocess
from colorama import Fore
import os

while True:
    path = os.getcwd()
    user_input = input(f'[{path}]$ ').strip()
    if user_input.lower() in ['q', 'quit', 'exit', 'e']:
        break
    if not user_input:
        continue
    try:
        if user_input.split()[0] == 'cd':
            try:
                os.chdir(user_input.split()[1])
            except IndexError:
                os.chdir(os.path.expanduser('~'))
            continue
        result = subprocess.run(user_input, shell=True)
        if result.returncode != 0:
            print(Fore.YELLOW + f'exit code: {result.returncode}' + Fore.RESET)
    except KeyboardInterrupt:
        print()
        continue
    except Exception as e:
        print(Fore.RED + str(e) + Fore.RESET)

print(Fore.BLUE + 'Thanks for using this shell!' + Fore.RESET)