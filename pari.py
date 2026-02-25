import os
import sys
import subprocess
import time
import threading
import random

# --- AUTO INSTALL REQUIREMENTS ---
def install_requirements():
    try:
        import colorama
    except ImportError:
        print("Installing required modules... please wait.")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "colorama"])
        print("Modules installed successfully!\n")

install_requirements()

from colorama import Fore, Style, init
init(autoreset=True)

# --- USER INPUTS ---
header_name = input(Fore.GREEN + "Enter Header [Default: HACKER]: ") or "HACKER"
shell_name = input(Fore.GREEN + "Enter Shell Name [Default: PARI]: ") or "PARI"

def clear_screen():
    os.system('clear')

# --- ANIMATION BOXES (Right Side Aligned) ---
# Box coordinates: Starts from column 40 to stay on the right
def radar_box(stop_event):
    chars = ["(  O  )", "(   O )", "(    O)", "(O    )", "( O   )"]
    i = 0
    while not stop_event.is_set():
        # Using ANSI escape codes to position on the right side
        print(f"\033[2;40H{Fore.RED}+---------------------------------------+")
        for line in range(3, 8):
            print(f"\033[{line};40H|                                       |")
        print(f"\033[5;52H{Fore.WHITE}RADAR: {Fore.RED}{chars[i % 5]}")
        print(f"\033[8;40H{Fore.RED}+---------------------------------------+")
        i += 1
        time.sleep(0.3)

def matrix_box(stop_event, shell):
    last_name_time = time.time()
    show_name = False
    while not stop_event.is_set():
        now = time.time()
        if now - last_name_time > 5:
            show_name = True
            if now - last_name_time > 7:
                last_name_time = now
                show_name = False

        print(f"\033[10;40H{Fore.GREEN}+---------------------------------------+")
        for line in range(11, 16):
            print(f"\033[{line};40H|                                       |")
        
        if show_name:
            print(f"\033[13;48H{Fore.YELLOW}>> {shell.upper()} <<")
        else:
            rain = "".join(random.choice("10$#!@") for _ in range(15))
            print(f"\033[13;50H{Fore.GREEN}{rain}")
            
        print(f"\033[16;40H{Fore.GREEN}+---------------------------------------+")
        time.sleep(0.15)

def main():
    clear_screen()
    
    # --- LARGE ASCII HEADER ---
    print(Fore.GREEN + Style.BRIGHT + "=" * 35)
    print(Fore.GREEN + Style.BRIGHT + f"  {header_name.upper()}")
    print(Fore.GREEN + Style.BRIGHT + "=" * 35)
    print(Fore.GREEN + " [ System Status: Online ]")
    print(Fore.GREEN + " [ Type '00' to Exit ]")

    stop_event = threading.Event()
    t1 = threading.Thread(target=radar_box, args=(stop_event,))
    t2 = threading.Thread(target=matrix_box, args=(stop_event, shell_name))
    
    t1.daemon = True
    t2.daemon = True
    t1.start()
    t2.start()

    try:
        while True:
            # Prompt stays on the left side
            prompt = f"\033[18;1H{Fore.GREEN}{shell_name}@termux:~$ {Style.RESET_ALL}"
            cmd = input(prompt).strip().lower()
            
            # Clear previous status line
            print("\033[19;1H" + " " * 38)
            
            if cmd == "00":
                print(f"{Fore.YELLOW}Exiting...")
                stop_event.set()
                break
            elif "pkg install" in cmd or "apt install" in cmd:
                print(f"\033[19;1H{Fore.RED}[!] INSTALLING PKG...")
            elif "error" in cmd:
                print(f"\033[19;1H{Fore.BLUE}[X] ERROR DETECTED")
            else:
                print(f"\033[19;1H{Fore.GREEN}[+] Executing: {cmd}")
            
    except KeyboardInterrupt:
        stop_event.set()
        print(f"\n{Fore.YELLOW}Shutting down...")

if __name__ == "__main__":
    main()
