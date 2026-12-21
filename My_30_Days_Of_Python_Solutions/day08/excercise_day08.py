"""Solutions for Day 8 dictionary exercises."""

# Create a dog dictionary and add its properties.
dog = {}
dog["name"] = "Buddy"
dog["color"] = "brown"
dog["breed"] = "Golden Retriever"
dog["legs"] = 4
dog["age"] = 3
print("Dog:", dog)

# Create a student dictionary with the requested information.
student = {
	"first_name": "Alex",
	"last_name": "Morgan",
	"gender": "non-binary",
	"age": 21,
	"marital_status": "single",
	"skills": ["Python", "data analysis"],
	"country": "United States",
	"city": "Seattle",
	"address": "123 Main Street",
}

print("Student dictionary length:", len(student))
print("Skills:", student["skills"])
print("Skills data type:", type(student["skills"]))

student["skills"].extend(["SQL", "communication"])
print("Updated skills:", student["skills"])

student_keys = list(student.keys())
student_values = list(student.values())
print("Student keys:", student_keys)
print("Student values:", student_values)

student_items = list(student.items())
print("Student items:", student_items)

del student["marital_status"]
print("Student after deleting marital_status:", student)

# Delete the dog dictionary as the requested dictionary removal example.
del dog
