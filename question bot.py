print("Welcome to your dimple quiz chatbot!")
print("Answer the question by typing a, b, c or d\n")

score = 0

questions = [
    {
        "question": "1. What is the capital of India?",
        "a": "Mumbai",
        "b": "Delhi",
        "c": "Chennai",
        "d": "Kolkata",
        "answer": "b"
    },
    {
        "question": "2. What is the largest planet in our solar system?",
        "a": "Earth",
        "b": "Jupiter",
        "c": "Mars",
        "d": "Saturn",
        "answer": "b"
    },
    {
        "question": "3. Who wrote the play 'Romeo and Juliet'?",
        "a": "William Shakespeare",
        "b": "Charles Dickens",
        "c": "George Orwell",
        "d": "Jane Austen",
        "answer": "a"
    },
    {
        "question": "4. What is the chemical symbol for water?",
        "a": "H2O",
        "b": "O2",
        "c": "CO2",
        "d": "HO2",
        "answer": "a"
    },
    {
        "question": "5. Which continent is the Sahara Desert located in?",
        "a": "Asia",
        "b": "Africa",
        "c": "Australia",
        "d": "South America",
        "answer": "b"
    },
    {
        "question": "6. What is the smallest prime number?",
        "a": "1",
        "b": "2",
        "c": "3",
        "d": "5",
        "answer": "b"
    },
    {
        "question": "7. Which gas do plants absorb during photosynthesis?",
        "a": "Oxygen",
        "b": "Carbon Dioxide",
        "c": "Nitrogen",
        "d": "Hydrogen",
        "answer": "b"
    },
    {
        "question": "8. Who is known as the 'Father of Computers'?",
        "a": "Isaac Newton",
        "b": "Albert Einstein",
        "c": "Charles Babbage",
        "d": "Nikola Tesla",
        "answer": "c"
    },
    {
        "question": "9. How many colors are there in a rainbow?",
        "a": "5",
        "b": "6",
        "c": "7",
        "d": "8",
        "answer": "c"
    },
    {
        "question": "10. Which ocean is the largest in the world?",
        "a": "Atlantic Ocean",
        "b": "Indian Ocean",
        "c": "Arctic Ocean",
        "d": "Pacific Ocean",
        "answer": "d"
    }
]

for q in questions:
    print(q["question"])
    print("a:", q["a"])
    print("b:", q["b"])
    print("c:", q["c"])
    print("d:", q["d"])

    user_ans = input("Your answer: ").lower()

    if user_ans == q["answer"]:
        print("Correct!\n")
        score += 1
    else:
        print("Wrong! Correct answer is:", q["answer"], "\n")

print("Your Final Score:", score, "/", len(questions))
