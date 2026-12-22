import subprocess
from colorama import Fore
while True:

    user_input = input('$ ').strip().lower()
    if user_input in ['q', 'quit', 'exit', 'e']:
        break
    if not user_input:
        continue
    args = user_input.split()
    try:
        result = subprocess.run(args)
        if result.returncode != 0:
            print(Fore.YELLOW + f'exit code: {result.returncode}' + Fore.RESET)
    except Exception as e:
        print(Fore.RED + str(e) + Fore.RESET)