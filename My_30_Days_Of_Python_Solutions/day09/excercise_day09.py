"""Solutions for Day 9 conditional exercises."""

# Level 1: driving age
age = int(input("Enter your age: "))
if age >= 18:
	print("You are old enough to learn to drive.")
else:
	print(f"You need {18 - age} more years to learn to drive.")

# Compare your age with mine.
my_age = 25
your_age = int(input("Enter your age: "))
if your_age > my_age:
	difference = your_age - my_age
	unit = "year" if difference == 1 else "years"
	print(f"You are {difference} {unit} older than me.")
elif your_age < my_age:
	difference = my_age - your_age
	unit = "year" if difference == 1 else "years"
	print(f"I am {difference} {unit} older than you.")
else:
	print("We are the same age!")

# Compare two numbers.
a = float(input("Enter number one: "))
b = float(input("Enter number two: "))
if a > b:
	print(f"{a:g} is greater than {b:g}")
elif a < b:
	print(f"{a:g} is smaller than {b:g}")
else:
	print(f"{a:g} is equal to {b:g}")

# Level 2: score to grade
score = float(input("Enter your score: "))
if 90 <= score <= 100:
	grade = "A"
elif 80 <= score < 90:
	grade = "B"
elif 70 <= score < 80:
	grade = "C"
elif 60 <= score < 70:
	grade = "D"
elif 0 <= score < 60:
	grade = "F"
else:
	grade = "Invalid score"
print("Grade:", grade)

# Determine the season from the entered month.
month = input("Enter a month: ").strip().lower()
seasons = {
	"autumn": {"september", "october", "november"},
	"winter": {"december", "january", "february"},
	"spring": {"march", "april", "may"},
	"summer": {"june", "july", "august"},
}
for season, months in seasons.items():
	if month in months:
		print("The season is", season.capitalize())
		break
else:
	print("Invalid month")

# Add a fruit only if it is not already present.
fruits = ["banana", "orange", "mango", "lemon"]
fruit = input("Enter a fruit: ").strip().lower()
if fruit in fruits:
	print("That fruit already exist in the list")
else:
	fruits.append(fruit)
	print(fruits)

# Level 3: inspect a person's skills and details.
person = {
	"first_name": "Asabeneh",
	"last_name": "Yetayeh",
	"age": 250,
	"country": "Finland",
	"is_married": True,
	"skills": ["JavaScript", "React", "Node", "MongoDB", "Python"],
	"address": {
		"street": "Space street",
		"zipcode": "02210",
	},
}

if "skills" in person:
	skills = person["skills"]
	print("Middle skill:", skills[len(skills) // 2])
	print("Has Python skill:", "Python" in skills)

	skill_set = set(skills)
	if {"React", "Node", "MongoDB"}.issubset(skill_set):
		print("He is a fullstack developer")
	elif {"Node", "Python", "MongoDB"}.issubset(skill_set):
		print("He is a backend developer")
	elif skill_set == {"JavaScript", "React"}:
		print("He is a front end developer")
	else:
		print("unknown title")

if person["is_married"] and person["country"] == "Finland":
	print(
		f"{person['first_name']} {person['last_name']} lives in "
		f"{person['country']}. He is married."
	)
