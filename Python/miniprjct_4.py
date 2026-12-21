questions = {
    "1. How many days are there in a week?": "7",
    "2. What is the capital of India?": "delhi",
    "3. How many legs does a dog have?": "4",
    "4. What is the colour of the sky?": "blue",
    "5. How many months are there in a year?": "12"
}
def ask(question, answer):
    user = input(question + " ")
    if user.strip().lower() == answer.lower():
        print("Correct!")
        return True
    else:
        print("Wrong!")
        return False
name = input("Enter your name: ")
score = 0
for question, answer in questions.items():
    if ask(question, answer):
        score += 1
print("\nYour score:", score, "/5")
if score == 5:
    print("Excellent!")
elif score >= 3:
    print("Good!")
else:
    print("Keep practising!")
with open("scores.txt", "a") as file:
    file.write(name + " - " + str(score) + "/5\n")
print("Score saved!")