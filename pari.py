import os
import sys
import time
import threading
from colorama import Fore, Style, init

init(autoreset=True)

# --- Configuration & Inputs ---
header_input = input(Fore.GREEN + "Enter Header [Default: HACKER]: ") or "HACKER"
shell_input = input(Fore.GREEN + "Enter Shell Name [Default: PARI]: ") or "PARI"

# Colors for specific triggers
PKG_COLOR = Fore.RED
ERR_COLOR = Fore.BLUE
TEXT_COLOR = Fore.GREEN

def clear_screen():
    os.system('clear')

def radar_box(stop_event):
    """Simple Radar Animation in Box 1"""
    chars = ["/", "-", "\\", "|"]
    i = 0
    while not stop_event.is_set():
        print(f"\033[2;2H{Fore.RED}[ BOX 1: RADAR ]")
        print(f"\033[3;2H+-----------+")
        print(f"\033[4;2H|    {chars[i % 4]}      |")
        print(f"\033[5;2H+-----------+")
        i += 1
        time.sleep(0.2)

def matrix_box(stop_event, shell_name):
    """Matrix Rain in Box 2 with Shell Name every 5s"""
    last_name_time = time.time()
    show_name = False
    
    while not stop_event.is_set():
        now = time.time()
        if now - last_name_time > 5:
            show_name = True
            if now - last_name_time > 7: # Show name for 2 seconds
                last_name_time = now
                show_name = False

        print(f"\033[2;20H{Fore.GREEN}[ BOX 2: MATRIX ]")
        print(f"\033[3;20H+------------------+")
        if show_name:
            print(f"\033[4;20H|    {shell_name}    |")
        else:
            import random
            rain = "".join(random.choice("01$#@!&") for _ in range(10))
            print(f"\033[4;20H|  {rain}  |")
        print(f"\033[5;20H+------------------+")
        time.sleep(0.1)

def main():
    clear_screen()
    print(f"{TEXT_COLOR}{Style.BRIGHT}{'='*30}")
    print(f"{TEXT_COLOR}{Style.BRIGHT}  WELCOME TO {header_input}")
    print(f"{TEXT_COLOR}{Style.BRIGHT}{'='*30}\n")

    stop_event = threading.Event()
    
    # Start animations
    t1 = threading.Thread(target=radar_box, args=(stop_event,))
    t2 = threading.Thread(target=matrix_box, args=(stop_event, shell_input))
    
    t1.start()
    t2.start()

    try:
        # Simulate Termux Environment
        print(f"\n\n\n\n\033[8;1H{TEXT_COLOR}{shell_input}@termux:~$ ", end="")
        while True:
            cmd = input()
            if "pkg install" in cmd or "apt install" in cmd:
                print(f"{PKG_COLOR}Installing package... Please wait.")
            elif "error" in cmd.lower():
                print(f"{ERR_COLOR}Error: Command not found or failed.")
            else:
                print(f"{TEXT_COLOR}Executing: {cmd}")
            print(f"{TEXT_COLOR}{shell_input}@termux:~$ ", end="")
    except KeyboardInterrupt:
        stop_event.set()
        t1.join()
        t2.join()
        print("\nExiting Custom Shell...")

if __name__ == "__main__":
    main()
