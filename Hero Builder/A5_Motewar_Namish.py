# FILE HEADER
# =========================================================
# ITSS 3311 - Assignment 5: Hero Builder Toolkit
# Student Name: Namish Motewar
# Date: October 2 2026
# File: hero_builder.py
#
# Description:
# A menu-driven RPG toolkit: create a hero, roll for damage,
# and level up. No recursion anywhere in this program.
# Uses: functions, parameters, default parameters, return values
# =========================================================

import random

def create_hero(name, role="Warrior"):
    return f"{name} the {role}"

def roll_damage(weapon, bonus=0):
    weapon_dam = random.randint(1, 10)
    total_damage = weapon_dam + bonus
    return f"{weapon} deals {weapon_dam} + {bonus} bonus = {total_damage} damage!"

def level_up(current_level, xp_earned=50):
    # Subtract the XP required for each level to allow multiple level-ups.
    while xp_earned >= current_level * 100:
        xp_earned -= current_level * 100
        current_level += 1
    
    return current_level

playing = True
while playing:
    print("\n1) Create a Hero\n2) Roll for Damage\n3) Level Up\nQ) Quit")
    option = input("Choose an option: ").upper()
    if option == "1":
        hero_name = input("Enter hero name: ")
        role_choice = input("Use default role (Warrior)? (Y/N): ")
        if role_choice.lower() == "n":
            role_name = input("Enter role: ")
            hero = create_hero(hero_name, role_name)
        else:
            hero = create_hero(hero_name)
        print(f"{hero} has entered the realm!")
    elif option == "2":
        weapon_name = input("Enter weapon: ")
        bonus_choice = input("Use default bonus (0)? (Y/N): ")
        if bonus_choice.lower() == "n":
            bonus = int(input("Enter bonus: "))
            damage = roll_damage(weapon_name, bonus)
        else:
            damage = roll_damage(weapon_name)
        print(damage)
    elif option == "3":
        current_level = int(input("Enter current level: "))
        xp_choice = input("Use default XP gain (50)? (Y/N): ")
        if xp_choice.lower() == "n":
            xp_gain = int(input("Enter XP gained: "))
            new_level = level_up(current_level, xp_gain)
        else:
            new_level = level_up(current_level)
        if new_level > current_level:
            print(f"You have leveled up! Your current level is {new_level}.")
        else:
            print(f"Not enough XP to level up. Still level {current_level}.")
    elif option == "Q":
        playing = False
    else:
        print("Invalid option. Please choose 1, 2, 3, or Q.")

print("Farewell, adventurer!")
