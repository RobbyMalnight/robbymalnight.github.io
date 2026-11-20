# Assignment-3-Krillion
# Base game template — feel free to expand this with your own logic, graphics, or engine.

import sys
import time
import random


def display_welcome():
    print("=" * 40)
    print("   Welcome to Krillion!")
    print("=" * 40)


def get_user_choice():
    while True:
        choice = input("\nYour move (or 'quit' to exit): ").strip().lower()
        if choice in ("quit", "q"):
            print("Thanks for playing!")
            sys.exit(0)
        elif choice:
            return choice
        else:
            print("Please enter a valid move.")


def main():
    display_welcome()
    score = 0
    print("\nStarting game loop... (press Ctrl+C or type 'quit' to stop)\n")

    try:
        while True:
            choice = get_user_choice()
            # --- TODO: Add your game logic here ---
            # Example: process_move(choice), update score, render screen, etc.
            score += 1
            print(f"Score: {score}")
    except KeyboardInterrupt:
        print("\n\nGame interrupted. Final score: {}".format(score))


if __name__ == "__main__":
    main()