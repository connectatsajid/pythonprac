import random

"""
    - Creates 35 different Quizzes.
    - Create 50 multiple-choice questions for each quiz, in random order.
    - Provides the correct answer, and three random wrong answers for each question, in random order.
    - Writes the quizzes to 35 text files.
    - Writes the answer keys to 35 text files.
"""
capitals = {
    "Alabama": "Montgomery",
    "Alaska": "Juneau",
    "Arizona": "Phoenix",
    "Arkansas": "Little Rock",
    "California": "Sacramento",
    "Colorado": "Denver",
    "Connecticut": "Hartford",
    "Delaware": "Dover",
    "Florida": "Tallahassee",
    "Georgia": "Atlanta",
    "Hawaii": "Honolulu",
    "Idaho": "Boise",
    "Illinois": "Springfield",
    "Indiana": "Indianapolis",
    "Iowa": "Des Moines",
    "Kansas": "Topeka",
    "Kentucky": "Frankfort",
    "Louisiana": "Baton Rouge",
    "Maine": "Augusta",
    "Maryland": "Annapolis",
    "Massachusetts": "Boston",
    "Michigan": "Lansing",
    "Minnesota": "Saint Paul",
    "Mississippi": "Jackson",
    "Missouri": "Jefferson City",
    "Montana": "Helena",
    "Nebraska": "Lincoln",
    "Nevada": "Carson City",
    "New Hampshire": "Concord",
    "New Jersey": "Trenton",
    "New Mexico": "Santa Fe",
    "New York": "Albany",
    "North Carolina": "Raleigh",
    "North Dakota": "Bismarck",
    "Ohio": "Columbus",
    "Oklahoma": "Oklahoma City",
    "Oregon": "Salem",
    "Pennsylvania": "Harrisburg",
    "Rhode Island": "Providence",
    "South Carolina": "Columbia",
    "South Dakota": "Pierre",
    "Tennessee": "Nashville",
    "Texas": "Austin",
    "Utah": "Salt Lake City",
    "Vermont": "Montpelier",
    "Virginia": "Richmond",
    "Washington": "Olympia",
    "WestVirginia": "Charleston",
    "Wisconsin": "Madison",
    "Wyoming": "Cheyenne",
}

# Generate 35 quiz files.
for quiz_num in range(35):
    # TODO: Create the quiz and answer key files.
    states = [k for k in capitals.keys()]
    random.shuffle(states)
    with open(f"data/capitalsquiz{quiz_num+1}.txt", "w") as f, open(
        f"data/capitalsquiz_answers{quiz_num+1}.txt", "w"
    ) as af:
        capital = [v for v in capitals.values()]
        random.shuffle(capital)
        f.write("Name:\n\nDate:\n\nPeriod:\n\n")
        f.write(f"State Capitals Quiz (Form {quiz_num+1})".center(80))
        for i in range(len(states)):
            options = [
                capital[random.randint(0, 49)],
                capital[random.randint(0, 49)],
                capital[random.randint(0, 49)],
                capitals[states[i]],
            ]
            random.shuffle(options)
            f.write(
                f"\n{i+1}. What is the capital of {states[i]}?\nAnskey: {capitals[states[i]]}"
            )
            f.write(f"\nA. {options[0]}")
            f.write(f"\nB. {options[1]}")
            f.write(f"\nC. {options[2]}")
            f.write(f"\nD. {options[3]}\n")
            for op in options:
                if op == capitals[states[i]]:
                    af.write(
                        f"{i+1}. {"ABCD"[options.index(op)]} ({capitals[states[i]]})\n"
                    )
