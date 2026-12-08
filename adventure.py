#!/usr/bin/env python3
"""The Lost Lab Notebook - a small command-line choose-your-own-adventure game.

Run it:
    python3 adventure.py          # play interactively
    python3 adventure.py --auto 1,2   # replay a fixed list of choices (for testing)
"""
import sys

STORY = {
    "start": {
        "text": (
            "You wake up in the campus computer lab. The lights are off, and your "
            "project is due tomorrow. Your lab notebook is missing."
        ),
        "choices": [
            ("Search the desks", "desks"),
            ("Check the server room", "server_room"),
        ],
    },
    "desks": {
        "text": (
            "Under a pile of sticky notes you find a coffee-stained clue: "
            "'Look where the fans are loudest.'"
        ),
        "choices": [
            ("Head to the server room", "server_room"),
            ("Check the vending machine first", "vending"),
        ],
    },
    "vending": {
        "text": "The vending machine is empty, but someone taped a key card to its side.",
        "choices": [
            ("Take the key card to the server room", "server_room_key"),
            ("Leave it and go back to the desks", "desks"),
        ],
    },
    "server_room": {
        "text": "The server room door is locked. A key-card reader blinks red.",
        "choices": [
            ("Look for a key card", "vending"),
            ("Give up and go home", "end_home"),
        ],
    },
    "server_room_key": {
        "text": (
            "You swipe the key card. The door clicks open. On top of the rack, "
            "right next to the loudest fan, sits your lab notebook."
        ),
        "choices": [
            ("Grab it and finish the project", "end_win"),
            ("Read the last page first", "last_page"),
        ],
    },
    "last_page": {
        "text": (
            "The last page says: 'Remember to push to GitHub.' You grab the notebook "
            "and head straight for your laptop."
        ),
        "choices": [("Finish the project", "end_win")],
    },
    "end_win": {
        "text": "You finish the project just before the deadline. You win!",
        "ending": True,
    },
    "end_home": {
        "text": "You go home without the notebook. The project stays unfinished. The end.",
        "ending": True,
    },
}


def ask(node, auto_choices):
    choices = node["choices"]
    for i, (label, _) in enumerate(choices, start=1):
        print(f"  {i}. {label}")
    while True:
        if auto_choices:
            raw = auto_choices.pop(0)
            print(f"> {raw}")
        else:
            try:
                raw = input("> ").strip()
            except EOFError:
                print("\nGoodbye!")
                sys.exit(0)
        if raw.isdigit() and 1 <= int(raw) <= len(choices):
            return choices[int(raw) - 1][1]
        print(f"Please enter a number from 1 to {len(choices)}.")


def play(auto_choices):
    print("=== The Lost Lab Notebook ===\n")
    current = "start"
    while True:
        node = STORY[current]
        print(node["text"])
        if node.get("ending"):
            print("\nThanks for playing!")
            return
        print()
        current = ask(node, auto_choices)
        print()


def main(argv):
    auto = []
    if len(argv) >= 2 and argv[1] == "--auto":
        auto = [c.strip() for c in (argv[2] if len(argv) > 2 else "").split(",") if c.strip()]
    play(auto)


if __name__ == "__main__":
    main(sys.argv)
