# Krillion Obscure Response Game
# Baseline — 4 rounds with visible countdown timer, fresh start each round

import sys
import time
import random


PROMPTS = [
    {
        "prompt": "Name a country you can study abroad in (according to CUAbroad's website)",
        "answers": {
            "plankton": ["Italy", "Ireland", "France"],
            "schooler": ["UK", "Australia", "Spain", "Japan", "Germany"],
            "rare": ["Brazil", "Mexico", "Egypt", "New Zealand", "Peru", "South Korea", "Austria", "Argentina"],
            "deep_cut": ["Fiji", "Iceland", "Uruguay"],
            "krillion": ["Faroe Islands", "Greenland", "Liechtenstein"],
        },
    },
    {
        "prompt": "Name a building on campus",
        "answers": {
            "plankton": ["Pryz", "Conway", "Maloney", "Mullen", "Caldwell", "Garvey", "Flather/Ryan/Reagan"],
            "schooler": ["Gibbons", "Shahan", "Mcgivney", "Pangborn", "Crough", "Mcmahon", "Columbus School of Law", "Hannan", "Leahy", "CV", "Kane/Medical Center", "Opus", "Mills N/S", "Dufour"],
            "rare": ["Father O' Conell", "McCortWard", "Ward", "Hartke", "St. Lawrence Village", "O'Boyle", "Aquinas"],
            "deep_cut": ["Nursing-Bio", "Gowan", "Curley", "Salve Regina", "Nugent", "Marist", "Power Plant"],
            "krillion": ["McCarthy"],
        },
    },
    {
        "prompt": "Name a stop on the Red Line metro",
        "answers": {
            "plankton": ["Brookland-CUA", "Shady Grove", "Glenmont"],
            "schooler": ["Metro Center", "Gallery Place/Chinatown", "Rhode Island", "Fort Totten", "Noma-Gallaudet"],
            "rare": ["Silver Spring", "Judiciary Square", "Farragut North", "Woodley Park", "Tenleytown-AU", "Friendship Heights", "Bethesda"],
            "deep_cut": ["Forest Glen", "Wheaton", "Takoma", "Cleveland Park", "Van Ness-UDC", "Medical Center", "North Bethesda"],
            "krillion": ["Twinbrook", "Grosvenor-strathmore"],
        },
    },
    {
        "prompt": "Name a course code (ex: PHIL (Philosophy)) (not counting courses at other universities)",
        "answers": {
            "plankton": ["ART", "BUS", "CHEM", "ECON", "EDUC", "ENG", "FREN", "HIST", "ITAL", "LANG", "NURS", "PHIL", "POL", "PSY", "SPAN", "TRS"],
            "schooler": ["ACCT", "ANTH", "ASL", "BIOL", "CEE", "CSC", "DNCE", "DR", "ENGR", "FIN", "GER", "GS", "HUM", "LAT", "LAW", "PHYS", "SAS", "MDIA"],
            "rare": ["ARPL", "BE", "BMAG", "CHN", "CLAS", "CRIM", "DA", "EE", "ENTR", "EURO", "GR", "IENG", "INFO", "SEM", "SOC", "UGS", "ME"],
            "deep_cut": ["AFRI", "APN", "ARAB", "ASWR", "CL", "CMGT", "ECST", "GL", "HUMM", "HUMR", "IRSH", "PLCY", "SARC", "SRES", "SSS", "WASH"],
            "krillion": ["LSC", "EAM"],
        },
    },
    # {
    #     "prompt": "Name a drink you can get at the Pryz Market",
    #     "answers": {
    #         "plankton": ["Coffee", "Tea", "Soda"],
    #         "schooler": ["Juice", "Water", "Milk"],
    #         "rare": ["Smoothie", "Lemonade", "Hot Chocolate"],
    #         "deep_cut": ["Tea Latte", "Cold Brew", "Espresso"],
    #         "krillion": ["Kombucha", "Matcha", "Chai"],
    #     },
    # },
]


def cls():
    """Clear console screen using ANSI escape sequence."""
    print("\033[H\033[J", end="")


def get_rarity_level(user_answer, prompt_data):
    """Check the rarity level of a user's answer for a given prompt."""
    answers = prompt_data["answers"]
    for level, ans_list in answers.items():
        if user_answer in ans_list:
            return level
    return "krillion"


def award_points(rarity_level):
    """Return points based on rarity level."""
    points = {
        "plankton": 10,
        "schooler": 25,
        "rare": 50,
        "deep_cut": 85,
        "krillion": 100,
    }
    return points.get(rarity_level, 0)


def format_time_left(seconds):
    """Format remaining time as MM:SS."""
    mins = seconds // 60
    secs = seconds % 60
    return f"{mins}:{secs:02d}"


def main():
    """Main game function - 4 rounds with 25-second timer."""
    total_score = 0
    current_round = 0

    def show_start_screen():
        cls()
        print("=" * 50)
        print("   Krillion - CUA Edition")
        print("=" * 50)
        print()
        print("Instructions:")
        print("- 4 rounds total")
        print("- Each round: 25 second timer")
        print("- Answers categorized by rarity (Plankton/ Schooler/ Rare/ Deep Cut/ Krillion)")
        print("- If you give an answer not in the list, you'll get 0 points and try again")
        print("- Press ENTER to start the game...")
        print()
        input()

    def show_round_start(round_num, prompt_data):
        """Show the start of a round with fresh interface."""
        cls()
        print("=" * 50)
        print(f"Round {round_num} of 4")
        print("=" * 50)
        print()
        print(f"Prompt: {prompt_data['prompt']}")
        print()
        print("-" * 40)
        print(f"Time remaining: {format_time_left(25)}  -->  answering earns points")
        print("-" * 40)
        print()
        print("Your answer: ", end="", flush=True)

    def show_result(is_time_up, points, user_answer="", prompt_data=None):
        """Show result and wait for Enter before next round."""
        cls()
        print("=" * 50)
        print(f"Round {current_round + 1} of 4")
        print("=" * 50)
        print()
        if is_time_up:
            print("⏰ TIME'S UP! No points awarded.")
        else:
            rarity_name = "Plankton" if points == 10 else "Schooler" if points == 25 else "Rare" if points == 50 else "Deep Cut" if points == 85 else "Krillion"
            print(f"✓ {rarity_name}! +{points} points")
            if user_answer:
                print(f"Your answer: {user_answer}")
        print()
        print(f"Current total score: {total_score}")
        print()
        print("Press Enter to continue to next round...")
        input()

    def play_round(round_num, prompt_data):
        """Play a single round with 25-second timer.
        
        Key features:
        - Fresh blank textbox for each round
        - Timer counts down at all times
        - After answer or time expiry: brief pause, then fresh start
        - Invalid answers don't count as Krillion, allow re-attempts"""
        nonlocal total_score, current_round
        start_time = time.time()
        elapsed = 0
        answer = None
        valid_answer_given = False

        show_round_start(current_round + 1, prompt_data)

        # Track time and display countdown
        while elapsed < 25:
            elapsed = time.time() - start_time
            remaining = 25 - int(elapsed)
            if remaining <= 0:
                break

            # Display countdown overwriting current line
            print(f"\rTime remaining: {format_time_left(remaining)}  ", end="", flush=True)

            # Check for input without blocking (non-blocking check)
            if sys.stdin in select.select([sys.stdin], [], [], 0.1)[0]:
                line = sys.stdin.readline().rstrip("\n")
                if line.strip():
                    answer = line.strip()
                    # Check if this answer is valid for this prompt
                    rarity = get_rarity_level(answer, prompt_data)
                    # If rarity is NOT \"krillion\", the answer is valid (in the known list)
                    if rarity != "krillion":
                        valid_answer_given = True
                    # If we have a valid answer, break and process it
                    if valid_answer_given:
                        break

        # Stop updating timer
        remaining = 25 - int(elapsed)

        if remaining <= 0:
            # Time expired - no points
            nonlocal_total_score = total_score  # temporarily capture
            cls()
            print("=" * 50)
            print(f"Round {current_round + 1} of 4")
            print("=" * 50)
            print()
            print("⏰ TIME'S UP! No points awarded.")
            print()
            print(f"Prompt: {prompt_data['prompt']}")
            print()
            total_score += 0
            current_round += 1
            time.sleep(1.5)
            return  # Return to main loop

        # User answered in time
        if not valid_answer_given:
            # No valid answer given within time limit
            cls()
            print("=" * 50)
            print(f"Round {current_round + 1} of 4")
            print("=" * 50)
            print()
            print("⏰ Time's up! No points awarded (no valid answer).")
            print()
            print(f"Prompt: {prompt_data['prompt']}")
            print()
            total_score += 0
            current_round += 1
            time.sleep(1.5)
            return

        # User answered in time with a valid answer
        user_answer = answer if answer else ""
        rarity = get_rarity_level(user_answer, prompt_data)
        points = award_points(rarity)
        total_score += points

        cls()
        print("=" * 50)
        print(f"Round {current_round + 1} of 4")
        print("=" * 50)
        print()
        rarity_names = {10: "Plankton", 25: "Schooler", 50: "Rare", 85: "Deep Cut", 100: "Krillion"}
        print(f"✓ {rarity_names[points]}! +{points} points")
        if user_answer:
            print(f"Your answer: {user_answer}")
        print()
        print(f"Current total score: {total_score}")
        print()
        print("Press Enter to continue to next round...")
        input()

    def show_final_score():
        cls()
        print("=" * 50)
        print("     GAME OVER")
        print("=" * 50)
        print()
        print(f"Your final score: {total_score}")
        print(f"Out of 400 possible points (4 rounds × 100 max)")
        print()
        print("Press Enter to exit...")
        input()


    # ---- Game start ----
    show_start_screen()

    current_round = 0
    while current_round < 4:
        play_round(current_round, PROMPTS[current_round])

    show_final_score()


if __name__ == "__main__":
    main()
PYEOF