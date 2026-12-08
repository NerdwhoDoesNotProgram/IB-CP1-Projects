# Testing for Final Project (UCAS: A Day in the Life)

import time as t

energy = 100
knowledge = 50
stress = 20
strength = 10
health = 100
grade = 100

points_earned = 0
total_possible_points = 0

current_time = "8:30 AM"
current_location = "UCAS Parking Lot"

tardies = 0
absences = 0
detentions = 0

parents_called = False
game_status = "playing"

backpack = []
collected_items = []
completed_activitie = []
defeated_tests = []
attendance_records = []

locations = [
    "UCAS Parking Lot",
    "Barren Building Hallway",
    "Programming Classroom",
    "Math Classroom",
    "Health Classroom",
    "Main Building Hallway",
    "Front Office",
    "Advisory Classroom",
    "Chemistry Classroom",
    "Public Speaking Classroom",
    "English Classroom",
    "AC Lunchroom",
    "Outside Courtyard",
    "Road Home",
    "Home Garage",
    "Bedroom"
]

locations_connection = [
    ("UCAS Parking Lot", "Barren Building Hallway"),
    ("UCAS Parking Lot", "Main Building Hallway"),
    ("UCAS Parking Lot", "AC Lunchroom"),
    ("UCAS Parking Lot", "Outside Courtyard"),
    ("Barren Building Hallway", "Advisory Classroom"),
    ("Barren Building Hallway", "Public Speaking Classroom"),
    ("Barren Building Hallway", "Chemistry Classroom"),
    ("Main Building Hallway", "Front Office"),
    ("Main Building Hallway", "Programming Classroom"),
    ("Main Building Hallway", "Math Classroom"),
    ("Main Building Hallway", "Health Classroom"),
    ("AC Lunchroom", "Outside Courtyard"),
    ("Outside Courtyard", "UCAS Parking Lot"),
    ("UCAS Parking Lot", "Road Home"),
    ("Road Home", "Home Garage"),
    ("Home Garage", "Bedroom")
]
# Figure out the time, and maybe use a dicitonary instead?
"""class_schedule = [
    ("Programming", "Ms. LaRose", "Programming Classroom", 9:00 AM, 9:53 AM),
    ("Math", "Mrs. Cannon", "Math Classroom", 10:00 AM, 10:53 AM),
    ("Health", "Mrs. Matthews", "Health Classroom", 11:00 AM, 11:53 AM),
    ("Advisory", "Ms. Paz", "Advisory Classroom", 12:00 PM, 12:23 PM),
    ("Lunch", "Cafeteria", "AC Lunchroom", 12:30 PM, 12:53 PM),
    ("Chemistry", "Mr. Johanson", "Chemistry Classroom", 1:00 PM, 1:53 PM),
    ("Public Speaking", "Ms. Paz", "Public Speaking Classroom", 2:00 PM, 2:53 PM),
    ("English", "Mr. Burns", "English Classroom", 3:00 PM, 3:53 PM)
]"""

english_passage = "Jordan had always considered himself a fairly organized student. Every morning, he followed nearly the same routine: he woke up early, packed his backpack, and left for school with enough time to spare. However, one Friday morning, everything seemed to go wrong. He misplaced his homework, forgot his lunch, and arrived at school just as the first bell rang. " "Rather than allowing the stressful morning to ruin his day, Jordan decided to adjust his plans. During lunch, he borrowed a notebook, completed the homework he had forgotten, and asked a friend to share some food. By the end of the day, he had completed everything he needed to do. Although the day had not gone according to plan, Jordan realized that being adaptable was sometimes more important than being perfectly organized."

english_questions = {
    "Question 1": {
        "Prompt" : "What problem did Jordan experience on Friday morning", 
        "Answer" : "He misplaced his homework, forgot his lunch, and arrived late.",
        "Points" : 10
    },

    "Question 2": {
        "Prompt" : "How did Jordan respond to his difficult morning?", 
        "Answer" : "He adjusted his plans and found ways to complete his responsibilities.",
        "Points" : 10
    },

    "Question 3": {
        "Prompt" : "What did Jordan do during lunch?", 
        "Answer" : "He borrowed a notebook, completed his homework, and got some food from a friend.",
        "Points" : 10
    },

    "Question 4": {
        "Prompt" : "What is the main lesson Jordan learned?", 
        "Answer" : "Being adaptable can be more important than being perfectly organized.",
        "Points" : 10
    },

    "Question 5": {
        "Prompt" : "Which word best describes Jordan's attitude at the end of the story?", 
        "Answer" : "Adaptable",
        "Points" : 10
    }
}

math_questions = {
    "Question 1": {
        "Prompt" : "Solve for x: 3x + 7 = 22", 
        "Answer" : 5,
        "Points" : 10
    },

    "Question 2": {
        "Prompt" : "A shirt costs $40 and is discounted by 25%. What is the sale price?", 
        "Answer" : 30,
        "Points" : 10
    },

    "Question 3": {
        "Prompt" : "What is the slope of a line passing through (2, 3) and (4, 7)?", 
        "Answer" : 2,
        "Points" : 10
    },

    "Question 4": {
        "Prompt" : "If a triangle has angles of 45 degrees and 65 degrees, what is its third angle?", 
        "Answer" : 70,
        "Points" : 10
    },

    "Question 5": {
        "Prompt" : "A car travels 150 miles in 3 hours. What is its average speed?", 
        "Answer" : 50,
        "Points" : 10
    }
}

chemistry_questions = {
    "Question 1": {
        "Prompt" : "SoWhat is the chemical symbol for sodium?", 
        "Answer" : "Na",
        "Points" : 10
    },

    "Question 2": {
        "Prompt" : "How many hydrogen atoms are in one molecule of H2O?", 
        "Answer" : 2,
        "Points" : 10
    },

    "Question 3": {
        "Prompt" : "What is the approximate pH of a neutral solution?", 
        "Answer" : 7,
        "Points" : 10
    },

    "Question 4": {
        "Prompt" : "What type of bond forms when atoms share electrons?", 
        "Answer" : "Covalent",
        "Points" : 10
    },

    "Question 5": {
        "Prompt" : "Balance this equation: H2 + O2 = H2O. What coefficient belongs in front of H2O?", 
        "Answer" : 2,
        "Points" : 10
    }
}