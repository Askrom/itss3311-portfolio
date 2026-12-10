# FILE HEADER
# =========================================================
# ITSS 3311 - Assignment 7: Hero Builder Part 3
# Student Name: Namish Motewar
# Date: October 31 2026
# File: hero_builder_part3.py
#
# Description:
# Makes Hero Builder crash-proof with exceptions and
# assertions, and proves it with plain assert tests.
# Uses: try/except/else/finally, raise, assert, file I/O
# =========================================================
#
# DEBUG NOTE:
# My get_rounds() rejected 0 and positive numbers.
# I found that by entering 0, 3, -2 and checking the results.
# The condition rounds < 0 was backward (rounds > 0).
# I changed it to rounds < 0 so only negative numbers raise ValueError

import random
SAVE_FILE = "hero_save.txt"

def roll_damage(weapon, bonus=0):
    assert bonus >= 0, "Bonus can't be negative"
    base = random.randint(1, 10)
    total = base + bonus
    message = f"{weapon} deals {base} + {bonus} bonus = {total} damage!"
    return total, message

def level_up(current_level, xp_earned=50):
    xp_needed = current_level * 100
    if xp_earned >= xp_needed:
        return current_level + 1
    return current_level

def get_level():
    while True:
        try:
            level = int(input("Enter hero level (1-20): "))
            if level > 20 or level < 1:
                raise ValueError("Level out of range")  # Bad user input needs an exception.
            return level
        except ValueError:
            print("Invalid level. Enter a whole number from 1 to 20.")

def get_rounds():
    while True:
        try:
            rounds = int(input("Rounds fought (0 if the hero fled): "))
            if rounds < 0:
                raise ValueError("Rounds can't be negative")
            return rounds
        except ValueError:
            print("Invalid rounds. Enter a whole number, 0 or more.")

def average_damage(total, rounds):
    assert total >= 0, "Total damage can't be negative"  # Used assert because a
                                                        # negative total is a code bug.
    try:
        return total/rounds
    except ZeroDivisionError:
        return 0

def load_hero(filename):
    hero = None
    try:
        with open(filename, "r") as f:
            line = f.read().strip()
            name, role, hero_id, email = line.split(",")
    except FileNotFoundError:
        print("No saved hero found. Using a guest hero.")
    except ValueError:
        print("Save file is damaged. Using a guest hero.")
    else:
        hero = {"name": name, "role": role}
    finally:
        print("Guild records check complete.")
    return hero

def run_battle(weapon, bonus, rounds):
    total = 0
    for round_number in range(1, rounds+1):
        damage, message = roll_damage(weapon, bonus)
        print(f"Round {round_number}: {message}")
        total += damage
    return total

def print_report(hero, level, rounds, total, average, new_level):
    print()
    print("===== BATTLE REPORT =====")
    print(f"Hero: {hero['name']} the {hero['role']}")
    print(f"Level: {level}")
    print(f"Rounds fought: {rounds}")
    print(f"Total damage: {total}")
    print(f"Average damage per round: {average:.1f}")
    if new_level > level:
        print(f"LEVEL UP! {hero['name']} is now level {new_level}!")
    print("=========================")

def test_average_normal():
    assert average_damage(30, 3) == 10

def test_average_zero_rounds():
    assert average_damage(25, 0) == 0

def test_average_negative_total():
    # To prove an error happens, we call it inside try, set a flag
    # in the except, then assert on the flag after the try/except.
    raised = False
    try:
        average_damage(-5, 2)
    except AssertionError:
        raised = True
    assert raised, "Negative total should have raised AssertionError"

def test_level_up():
    assert level_up(1, 100) == 2 
    assert level_up(1, 50) == 1 

def run_tests():
    test_average_normal()
    test_average_zero_rounds()
    test_average_negative_total()
    test_level_up()
    print("All tests passed!")

def main():
    run_tests()
    print("Welcome to Hero Builder Part 3: Battle Report!")
    hero = load_hero(SAVE_FILE)
    if hero is None:
        hero = {"name": "Guest", "role": "Warrior"}
    level = get_level()
    rounds = get_rounds()
    bonus = level // 5
    total = run_battle("Sword", bonus, rounds)
    average = average_damage(total, rounds)
    new_level = level_up(level, total * 10)
    print_report(hero, level, rounds, total, average, new_level)

if __name__ == "__main__":
    main()
