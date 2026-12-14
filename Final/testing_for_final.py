# Testing for Final Project (UCAS: A Day in the Life)

# ==================================================
# UCAS: A DAY IN THE LIFE
# ==================================================

import random

# LOCATIONS AND CONNECTIONS 

locations = {
    "Home Garage": ["Road Home", "Bedroom"],
    "Bedroom": ["Home Garage"],
    "Road Home": ["Home Garage", "UCAS Parking Lot"],
    "UCAS Parking Lot": [
        "Road Home",
        "Barren Building Hallway",
        "Main Building Hallway",
        "AC Lunchroom",
        "Outside Courtyard"
    ],
    "Barren Building Hallway": [
        "UCAS Parking Lot",
        "Advisory Classroom",
        "Public Speaking Classroom",
        "Chemistry Classroom"
    ],
    "Main Building Hallway": [
        "UCAS Parking Lot",
        "Front Office",
        "Programming Classroom",
        "Math Classroom",
        "Health Classroom",
        "English Classroom"
    ],
    "Front Office": ["Main Building Hallway"],
    "Programming Classroom": ["Main Building Hallway"],
    "Math Classroom": ["Main Building Hallway"],
    "Health Classroom": ["Main Building Hallway"],
    "Advisory Classroom": ["Barren Building Hallway"],
    "Chemistry Classroom": ["Barren Building Hallway"],
    "Public Speaking Classroom": ["Barren Building Hallway"],
    "English Classroom": ["Main Building Hallway"],
    "AC Lunchroom": ["UCAS Parking Lot", "Outside Courtyard"],
    "Outside Courtyard": ["UCAS Parking Lot", "AC Lunchroom"]
}


# CLASS SCHEDULE

class_schedule = {
    "Programming": {
        "teacher": "Ms. LaRose",
        "location": "Programming Classroom, Main Building",
        "start": 9 * 60,
        "end": 9 * 60 + 53
    },
    "Math": {
        "teacher": "Mrs. Cannon",
        "location": "Math Classroom, Main Building",
        "start": 10 * 60,
        "end": 10 * 60 + 53
    },
    "Health": {
        "teacher": "Mrs. Matthews",
        "location": "Health Classroom, Main Building",
        "start": 11 * 60,
        "end": 11 * 60 + 53
    },
    "Advisory": {
        "teacher": "Ms. Paz",
        "location": "Advisory Classroom, Barren Building",
        "start": 12 * 60,
        "end": 12 * 60 + 23
    },
    "Chemistry": {
        "teacher": "Mr. Johanson",
        "location": "Chemistry Classroom, Barren Building",
        "start": 13 * 60,
        "end": 13 * 60 + 53
    },
    "Public Speaking": {
        "teacher": "Ms. Paz",
        "location": "Public Speaking Classroom, Barren Building",
        "start": 14 * 60,
        "end": 14 * 60 + 53
    },
    "English": {
        "teacher": "Mr. Burns",
        "location": "English Classroom, Main Building",
        "start": 15 * 60,
        "end": 15 * 60 + 53
    }
}

# GRADE SYSTEM

assessment_possible_points = {
    "Programming Project": 20,
    "Math Test": 50,
    "Health Notes": 10,
    "Advisory Assignment": 15,
    "Chemistry Test": 100,
    "Public Speaking Quiz": 30,
    "English Test": 50
}

total_possible_points = sum(assessment_possible_points.values())

assessment_due_times = {
    "Programming Project": 9 * 60 + 53,
    "Math Test": 10 * 60 + 53,
    "Health Notes": 11 * 60 + 53,
    "Advisory Assignment": 12 * 60 + 23,
    "Chemistry Test": 13 * 60 + 53,
    "Public Speaking Quiz": 14 * 60 + 53,
    "English Test": 15 * 60 + 53}

homework_bonus = 2.5
extra_credit_bonus = 2.5

# TEST QUESTIONS

test_bank = {
    "Math Test": [
        {
            "question": "Solve: 3x + 7 = 22.",
            "choices": {
                "A": "3",
                "B": "5",
                "C": "7",
                "D": "9"
            },
            "answer": "B",
            "hint": "Subtract 7 from both sides, then divide by 3."
        },
        {
            "question": "A $40 shirt is discounted by 25%. What is the sale price?",
            "choices": {
                "A": "$10",
                "B": "$20",
                "C": "$30",
                "D": "$35"
            },
            "answer": "C",
            "hint": "Find 25% of $40, then subtract that amount."
        },
        {
            "question": "What is the slope between (2, 3) and (4, 7)?",
            "choices": {
                "A": "1",
                "B": "2",
                "C": "3",
                "D": "4"
            },
            "answer": "B",
            "hint": "Slope is the change in y divided by the change in x."
        },
        {
            "question": "A triangle has angles of 45 and 65 degrees. What is the third angle?",
            "choices": {
                "A": "60 degrees",
                "B": "65 degrees",
                "C": "70 degrees",
                "D": "80 degrees"
            },
            "answer": "C",
            "hint": "The angles in a triangle add up to 180 degrees."
        },
        {
            "question": "A car travels 150 miles in 3 hours. What is its average speed?",
            "choices": {
                "A": "30 mph",
                "B": "40 mph",
                "C": "50 mph",
                "D": "60 mph"
            },
            "answer": "C",
            "hint": "Divide the distance by the time."
        }
    ],

    "English Test": [
        {
            "question": "What problem did Jordan experience on Friday morning?",
            "choices": {
                "A": "He missed the bus and forgot his backpack.",
                "B": "He misplaced his homework, forgot lunch, and arrived as the bell rang.",
                "C": "He overslept and decided not to attend school.",
                "D": "He lost his notebook during class."
            },
            "answer": "B",
            "hint": "Look at the list of things that went wrong at the beginning."
        },
        {
            "question": "How did Jordan respond to his difficult morning?",
            "choices": {
                "A": "He gave up on his responsibilities.",
                "B": "He asked his teacher to excuse all his work.",
                "C": "He adjusted his plans and found ways to finish his responsibilities.",
                "D": "He went home early."
            },
            "answer": "C",
            "hint": "Think about what Jordan did instead of letting the morning ruin his day."
        },
        {
            "question": "What did Jordan do during lunch?",
            "choices": {
                "A": "He borrowed a notebook, completed homework, and got food from a friend.",
                "B": "He studied for an upcoming test.",
                "C": "He went to the library and called his parents.",
                "D": "He skipped lunch to finish his homework."
            },
            "answer": "A",
            "hint": "The passage describes three things he did at lunch."
        },
        {
            "question": "What is the main lesson of the passage?",
            "choices": {
                "A": "Being organized is the only way to succeed.",
                "B": "A bad morning always leads to a bad day.",
                "C": "Friends should complete your homework for you.",
                "D": "Being adaptable can be more important than being perfectly organized."
            },
            "answer": "D",
            "hint": "Look at the final sentence of the passage."
        },
        {
            "question": "Which word best describes Jordan at the end of the day?",
            "choices": {
                "A": "Careless",
                "B": "Adaptable",
                "C": "Unmotivated",
                "D": "Disorganized"
            },
            "answer": "B",
            "hint": "Jordan changes his plans and still gets everything done."
        }
    ],

    "Chemistry Test": [
        {
            "question": "What is the chemical symbol for sodium?",
            "choices": {
                "A": "S",
                "B": "So",
                "C": "Na",
                "D": "N"
            },
            "answer": "C",
            "hint": "Its symbol comes from the Latin name natrium."
        },
        {
            "question": "How many hydrogen atoms are in one H2O molecule?",
            "choices": {
                "A": "1",
                "B": "2",
                "C": "3",
                "D": "4"
            },
            "answer": "B",
            "hint": "Look at the small number after the H."
        },
        {
            "question": "What is the pH of a neutral substance?",
            "choices": {
                "A": "0",
                "B": "5",
                "C": "7",
                "D": "14"
            },
            "answer": "C",
            "hint": "It is halfway between the acidic and basic ends of the pH scale."
        },
        {
            "question": "What type of bond forms when atoms share electrons?",
            "choices": {
                "A": "Ionic",
                "B": "Covalent",
                "C": "Metallic",
                "D": "Hydrogen"
            },
            "answer": "B",
            "hint": "The word starts with the same sound as 'cooperate.'"
        },
        {
            "question": "When balancing H2 + O2 -> H2O, what coefficient goes before H2O?",
            "choices": {
                "A": "1",
                "B": "2",
                "C": "3",
                "D": "4"
            },
            "answer": "B",
            "hint": "The balanced equation is 2H2 + O2 -> 2H2O."
        },
        {
            "question": "Which particle has a negative electrical charge?",
            "choices": {
                "A": "Proton",
                "B": "Neutron",
                "C": "Electron",
                "D": "Nucleus"
            },
            "answer": "C",
            "hint": "It is found outside the nucleus."
        },
        {
            "question": "What is the chemical formula for carbon dioxide?",
            "choices": {
                "A": "CO",
                "B": "CO2",
                "C": "C2O",
                "D": "C2O2"
            },
            "answer": "B",
            "hint": "It contains one carbon atom and two oxygen atoms."
        },
        {
            "question": "What is the number of protons in an atom called?",
            "choices": {
                "A": "Atomic mass",
                "B": "Atomic number",
                "C": "Neutron count",
                "D": "Electron shell"
            },
            "answer": "B",
            "hint": "This number identifies the element."
        },
        {
            "question": "Which of these is a chemical change?",
            "choices": {
                "A": "Melting ice",
                "B": "Tearing paper",
                "C": "Dissolving sugar",
                "D": "Iron rusting"
            },
            "answer": "D",
            "hint": "A chemical change creates a new substance."
        },
        {
            "question": "How many oxygen atoms are in 3CO2?",
            "choices": {
                "A": "2",
                "B": "3",
                "C": "5",
                "D": "6"
            },
            "answer": "D",
            "hint": "There are two oxygen atoms in each molecule, and there are three molecules."
        }
    ],

    "Public Speaking Quiz": [
        {
            "question": "What is one important purpose of a speech introduction?",
            "choices": {
                "A": "To introduce the topic and gain the audience's attention.",
                "B": "To repeat the conclusion.",
                "C": "To list every source.",
                "D": "To explain every detail immediately."
            },
            "answer": "A",
            "hint": "Think about what the audience needs at the beginning of a speech."
        },
        {
            "question": "What is a thesis statement?",
            "choices": {
                "A": "A list of vocabulary words.",
                "B": "The main claim or central idea of a speech.",
                "C": "A joke used to start a presentation.",
                "D": "The final sentence of every paragraph."
            },
            "answer": "B",
            "hint": "It communicates the main point."
        },
        {
            "question": "Why is eye contact useful during a speech?",
            "choices": {
                "A": "It helps the speaker read faster.",
                "B": "It makes the speech shorter.",
                "C": "It helps the speaker connect with the audience.",
                "D": "It replaces the need to prepare."
            },
            "answer": "C",
            "hint": "Think about how a speaker builds a connection with listeners."
        }
    ]
}

# GAME VARIABLES

def reset_game():
    global game

    game = {
        "energy": 100,
        "knowledge": 50,
        "stress": 20,
        "strength": 10,

        "grade": 100,
        "points_earned": 0,

        "current_time": 8 * 60 + 25,
        "current_location": "Home Garage",

        "tardies": 0,
        "tardy_detentions_issued": 0,
        "absences": 0,
        "detentions": 0,

        "parents_called": False,
        "game_status": "playing",

        "inventory": [],
        "collected_items": [],
        "completed_activities": [],
        "defeated_tests": [],
        "attendance_records": [],
        "class_arrival_times": {},

        "assessment_scores": {
            name: None for name in assessment_possible_points
        },

        "homework_completed": [],
        "extra_credit_completed": False,

        "garage_code": "",
        "garage_unlocked": True,
        "has_left_home": False
    }

# BASIC HELPER FUNCTIONS

def get_time_string(minutes):
    hour = minutes // 60
    minute = minutes % 60

    if hour == 0:
        display_hour = 12
        period = "AM"
    elif hour < 12:
        display_hour = hour
        period = "AM"
    elif hour == 12:
        display_hour = 12
        period = "PM"
    else:
        display_hour = hour - 12
        period = "PM"

    return f"{display_hour}:{minute:02d} {period}"

def get_daily_schedule():
    schedule = []

    for class_name, info in class_schedule.items():
        schedule.append((
            info["start"],
            class_name,
            info["teacher"],
            info["location"],
            info["end"]
        ))

    # Add lunch to the schedule
    schedule.append((
        12 * 60 + 30,
        "Lunch",
        "No teacher",
        "AC Lunchroom",
        12 * 60 + 53
    ))

    schedule.sort()

    return schedule

def show_schedule():
    schedule = get_daily_schedule()

    print("\n========== YOUR SCHOOL SCHEDULE ==========")

    for start, name, teacher, location, end in schedule:
        start_time = get_time_string(start)
        end_time = get_time_string(end)

        print(f"\n{name}")
        print(f"Time: {start_time} - {end_time}")
        print(f"Teacher: {teacher}")
        print(f"Location: {location}")

    print("\n==========================================")

    current_time = game["current_time"]
    current_class = None
    next_class = None

    for item in schedule:
        if item[0] <= current_time < item[4]:
            current_class = item

        elif item[0] > current_time and next_class is None:
            next_class = item

    if current_class is not None:
        print(f"\nCURRENTLY: {current_class[1]}")
        print(f"You should be at: {current_class[3]}")

    elif next_class is not None:
        print(f"\nNEXT UP: {next_class[1]}")
        print(f"Location: {next_class[3]}")
        print(f"Starts at: {get_time_string(next_class[0])}")

    else:
        print("\nSchool is over for the day!")


def show_schedule_status():
    schedule = get_daily_schedule()
    current_time = game["current_time"]

    for item in schedule:
        if item[0] <= current_time < item[4]:
            print(f"Scheduled now: {item[1]}")

            classroom_name = item[3].split(",")[0]

            if game["current_location"] != classroom_name:
                print(f"REMINDER: You should be at {item[3]}.")

            return

    for item in schedule:
        if item[0] > current_time:
            print(f"Next class: {item[1]} at {get_time_string(item[0])}")
            return

    print("Your school day is over.")


def change_stat(stat_name, amount):
    game[stat_name] += amount
    game[stat_name] = max(0, min(100, game[stat_name]))


def spend_energy(amount):
    change_stat("energy", -amount)

    if game["energy"] <= 0:
        game["game_status"] = "lost"
        print("\nYOU DIED!")
        print("You ran out of energy and could not continue.")
        return False

    return True


def calculate_grade(final_grade=False):
    earned_points = 0
    possible_points = 0

    for name, possible in assessment_possible_points.items():
        score = game["assessment_scores"][name]

        if score is not None:
            earned_points += score
            possible_points += possible

        elif final_grade or game["current_time"] >= assessment_due_times[name]:
            possible_points += possible

    game["points_earned"] = earned_points

    if possible_points > 0:
        school_grade = earned_points / possible_points * 100
    else:
        school_grade = 100

    bonus = len(game["homework_completed"]) * homework_bonus

    if game["extra_credit_completed"]:
        bonus += extra_credit_bonus

    game["grade"] = min(100, round(school_grade + bonus, 1))

    return game["grade"]


def show_stats():
    calculate_grade()

    print("\n========== YOUR STATS ==========")
    print(f"Energy:    {game['energy']}/100")
    print(f"Knowledge: {game['knowledge']}/100")
    print(f"Stress:    {game['stress']}/100")
    print(f"Strength:  {game['strength']}/100")
    print(f"Grade:     {game['grade']}%")
    print(f"Time:      {get_time_string(game['current_time'])}")
    print(f"Tardies:   {game['tardies']}")
    print(f"Absences:  {game['absences']}")
    print(f"Detentions:{game['detentions']}")
    print("================================")


def show_inventory():
    print("\n========== INVENTORY ==========")

    if len(game["inventory"]) == 0:
        print("Your inventory is empty.")
    else:
        for item in game["inventory"]:
            print("- " + item)

    print("================================")


def get_choice(prompt, valid_choices):
    while True:
        choice = input(prompt).strip().upper()

        if choice in valid_choices:
            return choice

        print("That is not a valid choice. Try again.")

# ATTENDANCE AND TIME

def check_attendance():
    for class_name, info in class_schedule.items():

        if class_name in game["attendance_records"]:
            continue

        if game["current_time"] >= info["end"]:
            arrival = game["class_arrival_times"].get(class_name)

            if arrival is None or arrival >= info["end"]:
                status = "Absent"
                game["absences"] += 1
                print(f"\nYou were marked absent from {class_name}.")

            elif arrival > info["start"]:
                status = "Tardy"
                game["tardies"] += 1
                print(f"\nYou were marked tardy to {class_name}.")

            else:
                status = "Present"
                print(f"\nYou were marked present for {class_name}.")

            game["attendance_records"].append(class_name)

    if game["tardies"] >= 3 * (game["tardy_detentions_issued"] + 1):
        game["detentions"] += 1
        game["tardy_detentions_issued"] += 1
        print("\nYou received a detention for being tardy three times!")

    """ if game["current_time"] >= 24 * 60:
        if game["absences"] >= 2 or game["detentions"] >= 2:
            game["parents_called"] = True
            game["game_status"] = "lost"

            print("\nThe school called your parents!")
            print("YOU DIED!")"""


def advance_time(minutes, check_for_attendance=True):
    game["current_time"] += minutes

    if check_for_attendance:
        check_attendance()

    if game["current_time"] >= 24 * 60:
        game["game_status"] = "lost"
        print("\nYOU DIED!")
        print("You stayed up until midnight.")


def get_class_info_for_location(location):
    for class_name, info in class_schedule.items():

        classroom_name = info["location"].split(",")[0]

        if classroom_name == location:
            return class_name, info

    return None, None


def record_class_arrival(location):
    class_name, info = get_class_info_for_location(location)

    if info is not None:
        if class_name not in game["class_arrival_times"]:
            if game["current_time"] <= info["end"]:
                game["class_arrival_times"][class_name] = game["current_time"]


def get_class_end_for_location(location):
    class_name, info = get_class_info_for_location(location)

    if info is not None:
        return info["end"]

    return None

def wait_until_class_ends():
    class_name, info = get_class_info_for_location(
        game["current_location"]
    )

    if info is None:
        print("\nYou are not in a classroom.")
        return

    current_time = game["current_time"]
    class_start = info["start"]
    class_end = info["end"]

    # If you arrive before class starts
    if current_time < class_start:
        minutes_left = class_start - current_time

        print(f"\nYou are waiting for {class_name} to begin.")
        print(f"The starting bell rings at {get_time_string(class_start)}.")
        print(f"Time remaining: {minutes_left} minutes.")

        advance_time(minutes_left)

        if game["game_status"] == "playing":
            print("\nBELL RINGS!")
            print(f"{class_name} is starting.")

    # If class is already underway
    elif current_time < class_end:
        minutes_left = class_end - current_time

        print(f"\nYou stay in {class_name} until the ending bell.")
        print(f"Time remaining: {minutes_left} minutes.")

        advance_time(minutes_left)

        if game["game_status"] == "playing":
            print("\nBELL RINGS!")
            print("You are now free to leave class.")

    else:
        print("\nThe class has already ended.")

# BIKING

def bike_to_school():
    print("\nYou get on your bike and head to UCAS.")
    print("The ride takes about 20 minutes.")

    if not spend_energy(15):
        return

    advance_time(20)

    if game["game_status"] == "playing":
        game["current_location"] = "UCAS Parking Lot"
        game["has_left_home"] = True
        print("\nYou arrive at the UCAS parking lot.")


def bike_home():
    energy_needed = 25

    print("\nYou are about to bike home.")
    print(f"You need approximately {energy_needed} energy for the ride.")
    print(f"Your current energy: {game['energy']}")

    if game["energy"] < energy_needed:
        print("\nWARNING: You may not have enough energy to make it home!")
        print("You should consider eating something or using an energy drink.")

        choice = get_choice(
            "\nDo you want to ride home anyway? (Y/N): ",
            ["Y", "N"]
        )

        if choice == "N":
            print("You decide to stay at school and recover some energy.")
            return

        print("\nYou start riding, but you run out of energy halfway home.")
        game["energy"] = 0
        game["game_status"] = "lost"
        print("YOU DIED!")
        print("You did not have enough energy to make it home.")
        return

    if not spend_energy(energy_needed):
        return

    print("\nYou ride your bike home.")
    advance_time(20)

    if game["game_status"] == "playing":
        game["current_location"] = "Home Garage"
        game["garage_unlocked"] = False
        print("\nYou arrive home, but the garage is locked!")
        garage_code_game()

# MOVEMENT

def show_exits():
    print("\nYou can go to:")

    available_exits = []

    for destination in locations[game["current_location"]]:
        if destination == "Bedroom" and not game["garage_unlocked"]:
            continue

        available_exits.append(destination)

    for index, destination in enumerate(available_exits, start=1):
        print(f"{index}. {destination}")

    return available_exits



def move_to_location(destination):
    current = game["current_location"]

    if destination not in locations[current]:
        print("You cannot go there.")
        return

    if destination == "Bedroom" and not game["garage_unlocked"]:
        print("The garage is still locked.")
        return

     # Prevent leaving a classroom only during its scheduled class
    class_name, class_info = get_class_info_for_location(current)

    if class_info is not None:
        class_start = class_info["start"]
        class_end = class_info["end"]

        if class_start <= game["current_time"] < class_end:
            print("\nYou cannot leave class before the bell!")
            print(f"Class ends at {get_time_string(class_end)}.")
            print("You must wait until the period is over.")
            return

    # Prevent leaving school before the end of the day
    if current == "UCAS Parking Lot" and destination == "Road Home":
        if game["current_time"] < 15 * 60 + 53:
            print("\nYou cannot leave school yet!")
            print("The school day ends at 3:53 PM.")
            return

        bike_home()
        return

    if current == "Home Garage" and destination == "Road Home":
        bike_to_school()
        return

    game["current_location"] = destination
    advance_time(1, check_for_attendance=False)

    record_class_arrival(destination)
    check_attendance()

    if game["game_status"] == "playing":
        print(f"\nYou walk to {destination}.")


# ITEMS

def collect_item(item):
    if item in game["collected_items"]:
        print("You have already collected this item.")
        return

    game["inventory"].append(item)
    game["collected_items"].append(item)

    print(f"\nYou collected: {item}")


def use_item():
    if len(game["inventory"]) == 0:
        print("\nYou have no items.")
        return

    show_inventory()

    item = input("\nWhich item would you like to use? ").strip()

    if item not in game["inventory"]:
        print("You do not have that item.")
        return

    if item == "Energy Drink":
        change_stat("energy", 30)
        game["inventory"].remove(item)
        print("\nYou drink the energy drink and gain 30 energy.")

    elif item == "Study Guide":
        change_stat("knowledge", 15)
        game["inventory"].remove(item)
        print("\nYou review the study guide and gain 15 knowledge.")

# TESTS

def ask_test_question(question_data):
    print("\n" + question_data["question"])

    choices = question_data["choices"].copy()
    correct_answer = question_data["answer"]

    if game["knowledge"] >= 60:
        print("\nHINT: " + question_data["hint"])

    if game["knowledge"] >= 75:
        wrong_answers = [
            letter for letter in choices
            if letter != correct_answer
        ]

        eliminated_answer = random.choice(wrong_answers)
        del choices[eliminated_answer]

        print("Your knowledge helps you eliminate one incorrect answer.")

    for letter, answer in choices.items():
        print(f"{letter}. {answer}")

    answer = get_choice(
        "\nYour answer (A-D): ",
        ["A", "B", "C", "D"]
    )

    if answer == correct_answer:
        print("\nCorrect! You earned 10 points.")
        change_stat("stress", -2)
        return 10

    print("\nIncorrect.")
    print(f"The correct answer was {correct_answer}.")

    change_stat("stress", 5)
    return 0


def take_test(test_name):
    if test_name in game["completed_activities"]:
        print("\nYou have already completed this test.")
        return

    questions = test_bank[test_name]
    score = 0

    print(f"\n========== {test_name.upper()} ==========")

    if test_name == "Chemistry Test":
        print("\nFINAL BOSS: THE CHEMISTRY EXAM!")

    print(f"This test is worth {len(questions) * 10} points.")

    for question in questions:
        if game["game_status"] != "playing":
            return

        score += ask_test_question(question)

        if game["game_status"] != "playing":
            return

    game["assessment_scores"][test_name] = score
    game["completed_activities"].append(test_name)
    game["defeated_tests"].append(test_name)

    calculate_grade()

    print("\n========== TEST COMPLETE ==========")
    print(f"Your score: {score}/{len(questions) * 10}")
    print(f"Your current grade: {game['grade']}%")
    print("===================================")

    advance_time(len(questions) * 5)

# ASSIGNMENTS

def complete_assignment(activity_name, points, energy_cost,
                         time_cost, knowledge_gain):

    if activity_name in game["completed_activities"]:
        print("\nYou have already completed this assignment.")
        return

    if game["energy"] <= energy_cost:
        print("\nYou do not have enough energy to complete this assignment.")
        return

    print(f"\nYou work on {activity_name}.")

    if not spend_energy(energy_cost):
        return

    change_stat("knowledge", knowledge_gain)
    change_stat("stress", 3)

    game["assessment_scores"][activity_name] = points
    game["completed_activities"].append(activity_name)

    advance_time(time_cost)

    calculate_grade()

    if game["game_status"] == "playing":
        print(f"\nYou earned {points} points.")
        print(f"Your current grade is {game['grade']}%.")

# CLASSROOM FUNCTIONS

def programming_class():
    print("\n========== PROGRAMMING ==========")
    print("Ms. LaRose is working on the final project.")

    print("1. Work on your project")
    print("2. Review your code")

    choice = get_choice("Choose: ", ["1", "2"])

    if choice == "1":
        complete_assignment(
            "Programming Project", 20, 15, 30, 10
        )

    elif choice == "2":
        if spend_energy(8):
            change_stat("knowledge", 8)
            advance_time(20)
            print("You review your code and improve your knowledge.")


def math_class():
    print("\n========== MATH CLASS ==========")
    print("Mrs. Cannon has a test ready for you.")
    take_test("Math Test")


def health_class():
    print("\n========== HEALTH CLASS ==========")
    print("Mrs. Matthews is going over today's notes.")

    print("1. Take notes")
    print("2. Review the lesson")

    choice = get_choice("Choose: ", ["1", "2"])

    if choice == "1":
        complete_assignment(
            "Health Notes", 10, 8, 20, 8
        )

    elif choice == "2":
        if spend_energy(5):
            change_stat("knowledge", 5)
            change_stat("stress", -3)
            advance_time(15)


def advisory_class():
    print("\n========== ADVISORY ==========")
    print("Ms. Paz has assigned some homework.")

    print("1. Complete the assignment")
    print("2. Study")

    choice = get_choice("Choose: ", ["1", "2"])
    if choice == "1":
        complete_assignment(
            "Advisory Assignment", 15, 10, 25, 8
        )

    elif choice == "2":
        if spend_energy(8):
            change_stat("knowledge", 8)
            advance_time(20)
            print("You spend some time studying.")


def chemistry_class():
    print("\n========== CHEMISTRY ==========")
    print("Mr. Johanson announces the chemistry test.")
    take_test("Chemistry Test")


def public_speaking_class():
    print("\n========== PUBLIC SPEAKING ==========")
    print("Ms. Paz welcomes everyone and reviews speech skills.")

    print("1. Take notes")
    print("2. Take the quiz")

    choice = get_choice("Choose: ", ["1", "2"])

    if choice == "1":
        if spend_energy(5):
            change_stat("knowledge", 8)
            advance_time(15)
            print("You take notes and learn about public speaking.")

    elif choice == "2":
        take_test("Public Speaking Quiz")


def english_class():
    print("\n========== ENGLISH ==========")
    print("Mr. Burns hands out a reading comprehension test.")

    print("\nREAD THE PASSAGE:\n")

    print(
        "Jordan had always considered himself a fairly organized "
        "student. Every morning, he followed nearly the same routine: "
        "he woke up early, packed his backpack, and left for school "
        "with enough time to spare. However, one Friday morning, "
        "everything seemed to go wrong. He misplaced his homework, "
        "forgot his lunch, and arrived at school just as the first "
        "bell rang.\n"
    )

    print(
        "Rather than allowing the stressful morning to ruin his day, "
        "Jordan decided to adjust his plans. During lunch, he borrowed "
        "a notebook, completed the homework he had forgotten, and "
        "asked a friend to share some food. By the end of the day, "
        "he had completed everything he needed to do. Although the "
        "day had not gone according to plan, Jordan realized that "
        "being adaptable was sometimes more important than being "
        "perfectly organized."
    )

    take_test("English Test")

# LUNCHROOM

def lunchroom():
    print("\n========== AC LUNCHROOM ==========")

    print("1. Eat lunch")
    print("2. Socialize with friends")
    print("3. Study")
    print("4. Explore the lunchroom")
    print("5. Leave")

    choice = get_choice("Choose: ", ["1", "2", "3", "4", "5"])

    if choice == "1":
        change_stat("energy", 20)
        change_stat("stress", -10)
        advance_time(8)
        print("You eat lunch and regain 20 energy.")

    elif choice == "2":
        change_stat("stress", -12)

        if spend_energy(3):
            advance_time(6)
            print("You spend time talking with friends.")

    elif choice == "3":
        if spend_energy(10):
            change_stat("knowledge", 10)
            advance_time(8)
            print("You spend lunch studying.")

    elif choice == "4":
        if "Energy Drink" not in game["collected_items"]:
            collect_item("Energy Drink")
        else:
            print("You have already found the energy drink.")

        advance_time(5)
 
# COURTYARD

def courtyard():
    print("\n========== OUTSIDE COURTYARD ==========")

    print("1. Play basketball or volleyball")
    print("2. Relax")
    print("3. Leave")

    choice = get_choice("Choose: ", ["1", "2", "3"])

    if choice == "1":
        if spend_energy(12):
            change_stat("strength", 8)
            change_stat("stress", -8)
            advance_time(20)
            print("You play sports and improve your strength.")

    elif choice == "2":
        change_stat("stress", -10)
        change_stat("energy", 5)
        advance_time(15)
        print("You relax outside for a while.")

# FRONT OFFICE

def front_office():
    print("\n========== FRONT OFFICE ==========")

    print("1. Make up an absence")
    print("2. Serve detention")
    print("3. Leave")

    choice = get_choice("Choose: ", ["1", "2", "3"])

    if choice == "1":
        if game["absences"] > 0:
            print("\nYou complete make-up work.")
            game["absences"] -= 1
            change_stat("knowledge", 5)
            advance_time(30)
            print("One absence has been made up.")
        else:
            print("You do not have any absences.")

    elif choice == "2":
        if game["detentions"] > 0:
            print("\nYou serve your detention.")
            game["detentions"] -= 1
            advance_time(30)
            print("Your detention is complete.")
        else:
            print("You do not have any detentions.")

# GARAGE CODE MINI GAME

def garage_code_game():
    print("\n========== GARAGE DOOR ==========")
    print("The garage door is locked!")
    print("You need to enter the four-digit code.")
    print("All four digits are different.")

    print("\nAfter each guess, you will receive two clues:")
    print("- Correct position: correct digit in the correct spot.")
    print("- Correct digit: correct digit in the wrong spot.")

    attempts = 0

    while not game["garage_unlocked"]:

        guess = input("\nEnter your four-digit guess: ").strip()

        if len(guess) != 4 or not guess.isdigit():
            print("Enter exactly four digits.")
            continue

        if len(set(guess)) != 4:
            print("The code cannot contain repeated digits.")
            continue

        attempts += 1

        correct_position = 0
        correct_digit = 0

        for index in range(4):
            if guess[index] == game["garage_code"][index]:
                correct_position += 1

            elif guess[index] in game["garage_code"]:
                correct_digit += 1

        if guess == game["garage_code"]:
            game["garage_unlocked"] = True

            print("\nThe garage door opens!")
            print(f"You figured out the code in {attempts} attempts.")

            if "Study Guide" not in game["collected_items"]:
                print("You find a study guide on the workbench.")
                collect_item("Study Guide")

        else:
            print(f"Correct position: {correct_position}")
            print(f"Correct digit, wrong position: {correct_digit}")

# AFTER-SCHOOL HOMEWORK

def show_homework():
    print("\n========== AFTER-SCHOOL HOMEWORK ==========")

    for assignment in ["Math Homework", "English Homework"]:
        if assignment in game["homework_completed"]:
            print(f"{assignment}: Completed")
        else:
            print(f"{assignment}: Not completed")

    if game["extra_credit_completed"]:
        print("Extra Credit: Completed")
    else:
        print("Extra Credit: Available")

    print(f"\nCurrent grade: {calculate_grade(final_grade=True)}%")
    print("===========================================")


def complete_homework(assignment_name):
    if assignment_name in game["homework_completed"]:
        print("\nYou have already completed this homework.")
        return

    energy_cost = 10
    time_cost = 30

    if game["energy"] <= energy_cost:
        print("\nYou do not have enough energy to complete this homework.")
        return

    print(f"\nYou sit down and work on {assignment_name}.")

    if not spend_energy(energy_cost):
        return

    game["homework_completed"].append(assignment_name)

    advance_time(time_cost)

    if game["game_status"] == "playing":
        print(f"\nYou completed {assignment_name}!")
        print(f"Your grade increased by {homework_bonus} percentage points.")
        print(f"Your new grade is {calculate_grade(final_grade=True)}%.")


def complete_extra_credit():
    if game["extra_credit_completed"]:
        print("\nYou have already completed the extra-credit assignment.")
        return

    energy_cost = 10
    time_cost = 25

    if game["energy"] <= energy_cost:
        print("\nYou do not have enough energy for extra credit.")
        return

    print("\nMr. Burns has left an optional reading assignment.")
    print("It will take about 25 minutes to complete.")

    choice = get_choice(
        "Would you like to do the extra credit? (Y/N): ",
        ["Y", "N"]
    )

    if choice == "N":
        print("You decide not to do the extra credit.")
        return

    if not spend_energy(energy_cost):
        return

    game["extra_credit_completed"] = True

    advance_time(time_cost)

    if game["game_status"] == "playing":
        print("\nYou completed the extra-credit assignment!")
        print(f"Your grade increased by {extra_credit_bonus} percentage points.")
        print(f"Your new grade is {calculate_grade(final_grade=True)}%.")

# BEDROOM

def bedroom():
    print("\n========== BEDROOM ==========")

    print("You are finally home.")
    print(f"Current time: {get_time_string(game['current_time'])}")
    print(f"Current grade: {calculate_grade(final_grade=True)}%")
    print(f"Energy: {game['energy']}/100")

    print("\nWhat would you like to do?")
    print("1. Complete Math homework")
    print("2. Complete English homework")
    print("3. Complete optional extra credit")
    print("4. View homework and grades")
    print("5. Use an item")
    print("6. Go to bed")

    choice = get_choice(
        "\nChoose: ",
        ["1", "2", "3", "4", "5", "6"]
    )

    if choice == "1":
        complete_homework("Math Homework")

    elif choice == "2":
        complete_homework("English Homework")

    elif choice == "3":
        complete_extra_credit()

    elif choice == "4":
        show_homework()

    elif choice == "5":
        use_item()

    elif choice == "6":
        end_game()

# LOCATION ACTIONS

def perform_location_action():
    location = game["current_location"]

    if location == "Programming Classroom":
        programming_class()

    elif location == "Math Classroom":
        math_class()

    elif location == "Health Classroom":
        health_class()

    elif location == "Advisory Classroom":
        advisory_class()

    elif location == "Chemistry Classroom":
        chemistry_class()

    elif location == "Public Speaking Classroom":
        public_speaking_class()

    elif location == "English Classroom":
        english_class()

    elif location == "AC Lunchroom":
        lunchroom()

    elif location == "Outside Courtyard":
        courtyard()

    elif location == "Front Office":
        front_office()

    elif location == "Bedroom":
        bedroom()

    elif location == "Home Garage":
        print("\nYou are in your garage.")
        print("You can go inside to your bedroom.")

    elif location == "UCAS Parking Lot":
        print("\nYou are in the UCAS parking lot.")
        print("Your bike is parked nearby.")

    elif location == "Road Home":
        print("\nYou are on the road between home and school.")

    else:
        print("\nYou are in the hallway.")
        print("You can explore the nearby classrooms.")

# END GAME

def end_game():
    final_grade = calculate_grade(final_grade=True)

    print("\n========== END OF THE DAY ==========")
    print(f"Final grade: {final_grade}%")
    print(f"School points earned: {game['points_earned']}/{total_possible_points}")
    print(f"Homework completed: {len(game['homework_completed'])}/2")
    print(f"Extra credit completed: {game['extra_credit_completed']}")
    print(f"Energy remaining: {game['energy']}")
    print(f"Tardies: {game['tardies']}")
    print(f"Unmade-up absences: {game['absences']}")
    print(f"Detentions remaining: {game['detentions']}")
    print(f"Bedtime: {get_time_string(game['current_time'])}")

    if game["current_time"] >= 23 * 60 + 59:
        print("\nYou went to bed too late!")

    elif final_grade < 90:
        print("\nYour final grade was below 90%.")

    elif game["absences"] > 0:
        print("\nYou still have unmade-up absences.")

    elif game["tardies"] > 1:
        print("\nYou had too many tardies.")

    elif game["detentions"] > 0:
        print("\nYou still have an unserved detention.")

    elif game["parents_called"]:
        print("\nYour parents were called.")

    else:
        print("\nCongratulations!")
        print("You survived Friday at UCAS!")
        print("You earned at least a 90% and got to bed on time.")
        game["game_status"] = "won"
        return

    game["game_status"] = "lost"
    print("\nYOU DIED!")
    print("GAME OVER")
 
# MAIN GAME

def play_game():
    print("\n======================================")
    print("       UCAS: A DAY IN THE LIFE")
    print("======================================")

    print("\nIt is Friday morning.")
    print("You have a full day of school ahead of you.")

    print("\nYour goals:")
    print("- Finish with at least a 90% grade.")
    print("- Have no more than one tardy.")
    print("- Make up any absences.")
    print("- Serve any detentions.")
    print("- Not have your parents called.")
    print("- Make it home on your bike.")
    print("- Get to bed before 11:59 PM.")

    print("\nYou are starting in your home garage.")
    print("You need to bike to school.")

    bike_to_school()

    while game["game_status"] == "playing":

        if game["energy"] <= 0:
            game["game_status"] = "lost"
            print("\nYOU DIED!")
            break

        print("\n======================================")
        print(f"Location: {game['current_location']}")
        print(f"Time: {get_time_string(game['current_time'])}")
        print(f"Energy: {game['energy']}/100")
        print(f"Grade: {calculate_grade()}%")
        show_schedule_status()
        print("======================================")

        print("\nWhat would you like to do?")
        print("1. Look around / take action")
        print("2. Move to another location")
        print("3. View stats")
        print("4. View inventory")
        print("5. Use an item")
        print("6. View school schedule")
        print("7. Wait until the bell")
        print("8. Quit game")

        choice = get_choice(
            "\nChoose an option: ",
            ["1", "2", "3", "4", "5", "6", "7", "8"]
        )

        if choice == "1":
            perform_location_action()

        elif choice == "2":
            available_exits = show_exits()

            destination_choice = input(
                "\nWhere would you like to go? "
            ).strip()

            if destination_choice.isdigit():

                destination_index = int(destination_choice) - 1

                if 0 <= destination_index < len(available_exits):
                    destination = available_exits[destination_index]
                    move_to_location(destination)

                else:
                    print("That is not a valid number.")

            elif destination_choice in available_exits:
                move_to_location(destination_choice)

            else:
                print("That is not a valid location.")

        elif choice == "3":
            show_stats()

        elif choice == "4":
            show_inventory()

        elif choice == "5":
            use_item()

        elif choice == "6":
            show_schedule()

        elif choice == "7":
            wait_until_class_ends()

        elif choice == "8":
            print("\nYou quit the game.")
            game["game_status"] = "quit"
            break

        if game["parents_called"]:
            game["game_status"] = "lost"
            print("\nYOU DIED!")
            break

# REPLAY SYSTEM

def main():
    while True:
        reset_game()

        game["garage_code"] = "".join(
            random.sample("0123456789", 4)
        )

        play_game()

        print("\nWould you like to play again?")
        choice = get_choice("Enter Y or N: ", ["Y", "N"])

        if choice == "N":
            print("\nThanks for playing UCAS: A Day in the Life!")
            break

main()