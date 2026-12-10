# Assignment 4: Student Grade Book Lookup

## What It Does
This Python program stores student names and their test scores in a dictionary. When run, it prompts the user for a student's name:
- If the student exists: It calculates and displays their average score, highest score, how many scores are above average, and all scores sorted from highest to lowest.
- If the student does not exist: It asks if the user wants to add them, collects comma-separated scores, updates the dictionary, and displays the same statistics.

## How to Run It
1. Ensure Python 3 is installed on your computer.
2. Download 'A4_Motewar_Namish.py' and open a terminal in its folder.
3. Run the script

## Discussion Prompt
An upsert is the fusion of an ‘update’ and ‘insert’. Where required it will both insert and update data in a database. Rather than 
performing an insert and an update as two distinct database operations, databases utilise an upsert as it avoids race conditions that 
can occur when two requests try to create data at the same time and produce duplicate data. Furthermore, it halves the number of 
communications between the database and an application. And it also streamlines an application’s code as it eliminates the need for 
additional conditional processing.
