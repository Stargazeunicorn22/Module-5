scores = {
    "Alice": 88,
    "Bob": 95,
    "Charlie": 72,
    "Diana": 91,
    "Ethan": 84
}

total = 0
for score in scores.values():
    total += score

average = total / len(scores)
print("Class average:", average)

highest_score = -1
top_student = ""

for name, score in scores.items():
    if score > highest_score:
        highest_score = score
        top_student = name

print("Highest score:", top_student, "with", highest_score)

student_name = input("Enter a student's name to look up: ")
result = scores.get(student_name, "Student not found.")
print("Score:", result)
