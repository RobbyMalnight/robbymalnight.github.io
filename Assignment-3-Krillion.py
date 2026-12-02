import sys
import time
import random
import threading
import os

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


class KrillionConsole:
    def __init__(self):
        self.total_score = 0
        self.current_round = 0
        self.game_over = False

    def start(self):
        """Start the game with a start screen."""
        cls()
        print("=" * 50)
        print("     KRILLION - CUA Edition")
        print("=" * 50)
        print()
        print("Instructions:")
        print("- 4 rounds total")
        print("- Each round: 25 second timer")
        print("- Answers categorized by rarity (Plankton/Schooler/Rare/Deep Cut/Krillion)")
        print("- Press ENTER after typing your answer")
        print()
        print("Press ENTER to start the game...")
        input()
        self.run_game()

    def run_game(self):
        """Run the 4-round game loop."""
        self.total_score = 0
        self.current_round = 0

        while self.current_round < 4 and not self.game_over:
            self.play_round()

        self.show_final_score()

    def play_round(self):
        """Play a single round with 25-second visible countdown timer."""
        prompt_data = PROMPTS[self.current_round]
        start_time = time.time()
        elapsed = 0
        answer = None

        cls()
        print("=" * 50)
        print(f"Round {self.current_round + 1} of 4")
        print("=" * 50)
        print()
        print(f"Prompt: {prompt_data['prompt']}")
        print()
        print("-" * 40)
        print(f"Time remaining: {format_time_left(25)}  -->  answering earns points")
        print("-" * 40)
        print()
        print("Your answer: ", end="", flush=True)

        # Track time and display countdown
        while elapsed < 25:
            elapsed = time.time() - start_time
            remaining = 25 - int(elapsed)
            if remaining <= 0:
                break

            # Display countdown overwriting current line
            print(f"\rTime remaining: {format_time_left(remaining)}  ", end="", flush=True)

            # Check for input without blocking (non-blocking check)
            # If input is available, read it
            if sys.stdin in select.select([sys.stdin], [], [], 0.1)[0]:
                # There's input available
                line = sys.stdin.readline().rstrip("\n")
                if line.strip():
                    answer = line.strip()
                    # We got an answer, but keep checking time
                    # Actually, let's just break and process the answer
                    break

        # Stop updating timer
        remaining = 25 - int(elapsed)
        if remaining <= 0:
            cls()
            print("=" * 50)
            print(f"Round {self.current_round + 1} of 4")
            print("=" * 50)
            print()
            print("⏰ TIME'S UP! No points awarded.")
            print()
            print(f"Prompt: {prompt_data['prompt']}")
            print()
            self.total_score += 0
            self.current_round += 1
            time.sleep(1.5)
            return

        # User answered in time
        user_answer = answer if answer else ""
        rarity = get_rarity_level(user_answer, prompt_data)
        points = award_points(rarity)
        self.total_score += points

        cls()
        print("=" * 50)
        print(f"Round {self.current_round + 1} of 4")
        print("=" * 50)
        print()
        print(f"✓ {self.get_rarity_level_name(points)}! +{points} points")
        if user_answer:
            print(f"Your answer: {user_answer}")
        print()
        print(f"Current total score: {self.total_score}")
        print()
        print("Press Enter to continue to next round...")
        input()
        self.current_round += 1

    def get_rarity_level_name(self, points):
        """Convert points to rarity level name."""
        levels = {10: "Plankton", 25: "Schooler", 50: "Rare", 85: "Deep Cut", 100: "Krillion"}
        return levels.get(points, "Unknown")

    def show_final_score(self):
        """Display the final score after all prompts."""
        cls()
        print("=" * 50)
        print("     GAME OVER")
        print("=" * 50)
        print()
        print(f"Your final score: {self.total_score}")
        print(f"Out of 400 possible points (4 rounds × 100 max)")
        print()
        print("Press Enter to exit...")
        input()


def main():
    game = KrillionConsole()
    game.start()


if __name__ == "__main__":
    main()