score = 0

print("===== Python Quiz Game =====")

answer = input("1. What does AI stand for? ")
if answer.lower() == "artificial intelligence":
    print("Correct!")
    score += 1
else:
    print("Wrong!")

answer = input("2. What is the capital of India? ")
if answer.lower() == "new delhi":
    print("Correct!")
    score += 1
else:
    print("Wrong!")

answer = input("3. How many days are there in a week? ")
if answer == "7":
    print("Correct!")
    score += 1
else:
    print("Wrong!")

answer = input("4. Which language are you learning? ")
if answer.lower() == "python":
    print("Correct!")
    score += 1
else:
    print("Wrong!")

answer = input("5. What is 5 + 5? ")
if answer == "10":
    print("Correct!")
    score += 1
else:
    print("Wrong!")

print("\nQuiz Finished!")
print("Your Score:", score, "/ 5")