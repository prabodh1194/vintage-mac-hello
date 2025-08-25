#!/usr/bin/env python3

import time
import sys
import os

def clear_screen():
    """Clear the terminal screen"""
    os.system('cls' if os.name == 'nt' else 'clear')

def vintage_mac_animation():
    """Display Hello World with vintage Mac animation"""
    # Vintage Mac color scheme (green on black)
    green = '\033[32m'
    reset = '\033[0m'
    
    # Vintage Mac screen border
    border_top = f"{green}┌────────────────────────────────────────────┐{reset}"
    border_bottom = f"{green}└────────────────────────────────────────────┘{reset}"
    empty_line = f"{green}│                                            │{reset}"
    
    # Hello World text
    text = "Hello, World!"
    
    # Animation sequence
    clear_screen()
    
    # Draw the screen frame
    print("\n\n")
    print(border_top)
    for i in range(8):
        if i == 4:  # Put text in the middle
            # Animate character by character
            visible_text = ""
            for char in text:
                visible_text += char
                clear_screen()
                print("\n\n")
                print(border_top)
                for j in range(8):
                    if j == 4:
                        current_text = visible_text.center(42)
                        print(f"{green}│{reset}{current_text}{green}│{reset}")
                    else:
                        print(empty_line)
                print(border_bottom)
                print("\n" + " " * 15 + f"{green}Vintage Macintosh 128K{reset}")
                time.sleep(0.1)
        else:
            print(empty_line)
    print(border_bottom)
    print("\n" + " " * 15 + f"{green}Vintage Macintosh 128K{reset}")
    
    # Final flourish
    time.sleep(1)
    print(f"\n{green}Press Ctrl+C to exit...{reset}")

if __name__ == "__main__":
    try:
        vintage_mac_animation()
        # Keep the program running to show the final screen
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\033[0m\nGoodbye!\n")
        sys.exit(0)