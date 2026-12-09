# FILE HEADER
# =========================================================
# ITSS 3311 - Assignment 4: Student Grade Book Lookup
# Student Name: Namish Motewar
# Date: September 18 2026
# File: grade_book_lookup.py
#
# Description:
# Looks up a student in a grade book dictionary. If found,
# reports stats. If not found, offers to add the student.
# Uses: dictionaries, lists, sum(), len(), max(), sorted()
# =========================================================


studict = {"Luffy": [67,68,91], "Nami": [100,98,83], "Corasan": [100,100,100]}
name = input("Enter a student's name: ")
isin = name in studict
if isin == True:
    name_data = studict[name]
    name_avg = round(sum(studict[name])/len(name_data), 2)
    name_max = max(name_data)
    print(f"{name}:{name_data}\n\tAverage: {name_avg}\n\tHighest: {name_max}")
    stulist = list(name_data)
    above_avg = 0
    for score in range(len(stulist)):       # Using range(len(stulist)) so score acts as the index number
        if stulist[score] > name_avg:
            above_avg += 1
    name_list = sorted(stulist, reverse = True)
    print(f"\tScores above average: {above_avg}\n\tSorted (highest to lowest): {name_list}")
else:
    other = input(f"{name} is not in the gradebook.\nWould you like to add {name}? Enter Y or N: ")
    if other.lower() == 'y':
        take_scores = input(f"Enter {name} scores, separated by commas: ")
        pieces = take_scores.split(",")
        new_scores = []
        for p in pieces:
            new_scores.append(int(p))
        studict[name] = new_scores
        name_data = studict[name]
        name_avg = round(sum(studict[name])/len(name_data), 2)
        name_max = max(name_data)
        print(f"{name}:{name_data}\n\tAverage: {name_avg}\n\tHighest: {name_max}")
        stulist = list(name_data)
        above_avg = 0
        for score in range(len(stulist)):
            if stulist[score] > name_avg:
                above_avg += 1
        name_list =  sorted(stulist, reverse = True)
        print(f"\tScores above average: {above_avg}\n\tSorted (highest to lowest): {name_list}")
