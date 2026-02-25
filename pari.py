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

# --- BOX 1: RADAR (Large & Top) ---
def radar_box(stop_event):
    chars = ["( ● )", "(  ●)", "(   )", "(●  )"]
    i = 0
    while not stop_event.is_set():
        print(f"\033[7;2H{Fore.RED}╔════════════════════════════════════╗")
        print(f"\033[8;2H║  {Fore.WHITE}RADAR SYSTEM: {Fore.RED}{chars[i % 4]}         ║")
        print(f"\033[9;2H╚════════════════════════════════════╝")
        i += 1
        time.sleep(0.3)

# --- BOX 2: MATRIX RAIN (Large & Bottom) ---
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

        print(f"\033[11;2H{Fore.GREEN}╔════════════════════════════════════╗")
        if show_name:
            print(f"\033[12;2H║{Fore.YELLOW}  >> SYSTEM USER: {shell.upper()} <<  {Fore.GREEN}║")
        else:
            rain = "".join(random.choice("10$#!@") for _ in range(25))
            print(f"\033[12;2H║  {Fore.GREEN}{rain}   ║")
        print(f"\033[13;2H╚════════════════════════════════════╝")
        time.sleep(0.15)

def main():
    clear_screen()
    
    # --- MEDIUM SIZE HEADER ---
    print(f"\n{Fore.GREEN}{Style.BRIGHT}    ╭───────────────────────────────╮")
    print(f"{Fore.GREEN}{Style.BRIGHT}    │       {header_name.center(21)}       │")
    print(f"{Fore.GREEN}{Style.BRIGHT}    ╰───────────────────────────────╯")

    stop_event = threading.Event()
    t1 = threading.Thread(target=radar_box, args=(stop_event,))
    t2 = threading.Thread(target=matrix_box, args=(stop_event, shell_name))
    
    t1.daemon = True
    t2.daemon = True
    t1.start()
    t2.start()

    try:
        # Move prompt down so it doesn't hit the boxes
        while True:
            prompt = f"\033[15;1H{Fore.GREEN}{shell_name}@termux:~$ {Style.RESET_ALL}"
            cmd = input(prompt).lower()
            
            # Reset line after command to keep UI clean
            print("\033[16;1H" + " " * 50, end="") 
            
            if "pkg install" in cmd or "apt install" in cmd:
                print(f"\033[16;1H{Fore.RED}[!] INSTALLING PACKAGE...")
            elif "error" in cmd:
                print(f"\033[16;1H{Fore.BLUE}[X] SYSTEM ERROR DETECTED")
            elif "exit" in cmd:
                break
            else:
                print(f"\033[16;1H{Fore.GREEN}[+] Executing: {cmd}")
            
            time.sleep(1)
            print("\033[16;1H" + " " * 60) # Clean status line
            
    except KeyboardInterrupt:
        stop_event.set()
        print(f"\n{Fore.YELLOW}Shutting down system...")

if __name__ == "__main__":
    main()
