# ITSS 3311 Final Project: Flee the Cursed Manor 👻🏚️😰
# Author: Namish Motewar
# Date: December 9th 2026
# Description: This program simulates a text adventure game where the player
# makes choices to navigate through a story with multiple paths
# and endings.


# ---------- Story data ----------
STORY = {
    "start": "The door slams shut behind you. Dust hangs in the air of the grand hall. Somewhere above, a woman's "
    "voice hums a lullaby. Your flashlight flickers. To your left, a staircase climbs into darkness. To your right, "
    "a corridor leads toward the old ritual chamber.",

    "stairs": "You climb the stairs. At the top, a long hallway stretches before you. One door is ajar — a child's "
    "bedroom, dolls arranged in a perfect circle on the floor. The humming is louder here. Behind you, the staircase "
    "has vanished. Only a closed door remains.",

    "corridor": "You move down the corridor. The walls are lined with faded portraits — every face has been scratched "
    "out. At the end, a heavy iron door bears the royal seal of Shah Jahan. The ritual chamber. Something knocks from "
    "the inside. Three times.",

    "bedroom": "You step into the bedroom. The dolls' heads turn toward you in unison. In the center of the circle "
    "lies a silver key. The humming stops. A voice whispers from the walls: 'One of us now. One of us now.'",

    "iron_door": "You press your hand to the iron door. It swings open on its own. Inside, a circle of black candles "
    "still burns after centuries. In the center, a woman in white kneels, weeping. She looks up. Her eyes are hollow. "
    "'My husband tried to bring me back,' she says. 'But he brought back something else.'",

    "key_taken": "You snatch the silver key. The dolls scream. The door behind you bursts open — but the hallway is "
    "gone. Only a black void waits, and from it, hundreds of pale hands reach toward you.",

    "run_bedroom": "You back out of the bedroom without touching the key. The dolls go still. The ajar door now shows "
    "the staircase again — rebuilt, impossibly, leading down. You run.",

    "speak_queen": "You ask the woman what escaped. She points to the shadows behind her. 'They are the ones the priests "
    "could not bind. They wear our faces. They copy our voices. They want out — and you opened the door.' "
    "The shadows stir.",

    "flee_queen": "You turn and run from the ritual chamber. Behind you, the woman screams — but it is not her voice. "
    "It is yours.",

    "escape_door": "You reach the grand hall. The front door stands open — but outside is not the road. It is an "
    "endless grey void, filled with whispering souls. The manor is keeping you in. But a small side door beside it "
    "leads to the garden, faintly lit by moonlight. You hear footsteps closing in.",

    "stay_choice": "The shadows pour from the ritual chamber. They surround you, mimicking your voice, your "
    "memories, your face. One of them smiles. 'You wanted to uncover our secret,' it says. 'Now you will keep it. "
    "Forever.'"
}

CHOICES = {
    "start": [
        ("Climb the staircase", "stairs"),
        ("Head to the ritual chamber", "corridor")
    ],
    "stairs": [
        ("Enter the child's bedroom", "bedroom"),
        ("Open the closed door behind you", "escape_door")
    ],
    "corridor": [
        ("Open the iron door", "iron_door"),
        ("Turn back", "start")
    ],
    "bedroom": [
        ("Take the silver key", "key_taken"),
        ("Leave it and run", "run_bedroom")
    ],
    "iron_door": [
        ("Speak to the weeping woman", "speak_queen"),
        ("Flee the chamber", "flee_queen")
    ],
    "key_taken": [
            ("Face the hands alone", "ending_spirits"),
            ("Whisper the queen's name — the ritual's true word", "ending_twist")
        ],
    "run_bedroom": [
        ("Descend the stairs to the grand hall", "escape_door")
    ],
    "speak_queen": [
            ("Stay and listen to the shadows", "stay_choice")
        ],
    "flee_queen": [
        ("Reach the grand hall", "escape_door")
    ],
    "escape_door": [
        ("Step through the front door into the void", "ending_spirits"),
        ("Slip out the side door into the garden", "ending_escape"),
        ("Go back for the silver key", "key_taken")
    ],
    "stay_choice": [
        ("Become one of them", "ending_twist")
    ]
}

ENDINGS = {
    "ending_escape": "You burst through the garden door as dawn breaks. The manor shrinks behind you in the mist. "
    "You survived. But as you drive away, your radio crackles — and your own voice whispers from the speakers: "
    "'Don't look back.' You never learn what the queen's ritual truly unleashed.",
    
    "ending_spirits": "The void swallows you. Hundreds of cold hands drag you into the grey, and the manor's door "
    "seals shut behind you. In the world outside, a new portrait appears on the corridor wall — your face, scratched "
    "out like all the rest. The manor has another soul. It always does.",

    "ending_twist": "You whisper the queen's true name, and the shadows freeze. The queen rises, smiles, and "
    "steps aside. 'The ritual needed a willing soul to complete it,' she says. 'It has waited centuries.' You "
    "feel your body hollow out — and something ancient steps inside. When the manor's door opens at last, it "
    "is not you who walks out. It is what escaped. And it is smiling."
}

# History of the paths the player has visited in this game.
choices = []

# ---------- Functions ----------
def get_name():
    name = input("Enter your name: ")
    return name

def print_welcome(name):
    print(f"Welcome to Flee the Cursed Manor, {name}!")

def get_story(path):
    return STORY[path]

def get_choices(path):
    return CHOICES[path]

def start_game():
    prologue = ("\nPROLOGUE\n\nCenturies ago, King Shah Jahan turned to forbidden black magic to resurrect his wife, "
    "who had died giving birth. During the ritual, something went wrong. The connection to the afterworld was torn open, "
    "and souls trapped in the mid-world slipped through into our own.\n\nThe priests performing the ritual could not force "
    "the spirits back. All they could do was bind them, sealing them within the manor where the ritual took place. The"
    " manor was locked and abandoned. Since that day, no one has entered.\n\nNo one has ever come out.\n\nYou are a paranormal"
    " investigator. The manor has stood sealed for centuries, and you have finally found a way in. Whatever secrets it "
    "holds, you intend to uncover them.\n\nBut the moment the door closes behind you, you understand the truth the legends "
    "left out:\n\nThe spirits are still inside 👻 And the manor is not going to let you leave 🏚️\n")
    return print(prologue)

def make_choice(path):
    while True:
        for i, choice in enumerate(CHOICES[path], start=1): # Used AI help to understand
            print(f"{i}. {choice[0]}")                      # the loop and enumerate func
        try:
            where = int(input("Enter your choice: "))
            if 1 <= where <= len(CHOICES[path]):
                return CHOICES[path][where - 1][1] # Used AI for choosing right index in tuple

            print("Invalid choice. Choose one of the numbers shown.")
        except ValueError:
            print("Invalid input. Please enter a number.")

def play_again():
    # Handling bad input
    while True:
        again = input("Would you like to play again (Y/N)?: ")
        if again.upper() == "Y":
            return "Y"
        elif again.upper() == "N":
            return "N"
        else:
            print("Invalid input. Please use Y or N.")

def print_end_message(name, ending):
    end = ENDINGS[ending]
    return end

# ---------- Main program ----------
def main():
    # Get the user's name
    name = get_name()
    # Print the welcome message and rules
    print_welcome(name)

    # Main game loop
    while True:
        # Start the game and get the first path
        choices.clear()
        start_game()
        current_path = "start"
        # Keep making choices until the player reaches an ending
        while current_path not in ENDINGS: # used AI for 'not in' func
            print(get_story(current_path))
            current_path = make_choice(current_path)
            choices.append(current_path)
        
        # Print the end message
        print(print_end_message(name, current_path))
        # Check if the user wants to play again
        replay = play_again()
        if replay != "Y":
            print("\nThank you for playing", name, "!\n\nFAREWELL!")
            break

if __name__ == "__main__":
    main()
