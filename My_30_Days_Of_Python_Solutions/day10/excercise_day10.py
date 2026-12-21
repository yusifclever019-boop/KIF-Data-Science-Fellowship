"""Solutions for Day 10 loop exercises."""

# Level 1: count from 0 to 10 with for and while loops.
for number in range(11):
	print(number)

number = 0
while number <= 10:
	print(number)
	number += 1

# Count down from 10 to 0 with for and while loops.
for number in range(10, -1, -1):
	print(number)

number = 10
while number >= 0:
	print(number)
	number -= 1

# Print a seven-row hash triangle.
for row in range(1, 8):
	print("#" * row)

# Print an 8 by 8 grid using nested loops.
for _ in range(8):
	row = []
	for _ in range(8):
		row.append("#")
	print(" ".join(row))

# Print each number and its square.
for number in range(11):
	print(f"{number} x {number} = {number * number}")

# Iterate through the programming-language list.
languages = ["Python", "Numpy", "Pandas", "Django", "Flask"]
for language in languages:
	print(language)

# Print even and odd numbers from 0 through 100.
for number in range(101):
	if number % 2 == 0:
		print(number)

for number in range(101):
	if number % 2 != 0:
		print(number)

# Level 2: sum numbers from 0 through 100.
total = 0
for number in range(101):
	total += number
print("The sum of all numbers is", total)

# Sum even and odd numbers separately.
sum_of_evens = 0
sum_of_odds = 0
for number in range(101):
	if number % 2 == 0:
		sum_of_evens += number
	else:
		sum_of_odds += number

print("The sum of all evens is", sum_of_evens)
print("The sum of all odds is", sum_of_odds)

# Level 3: find countries containing "land".
from pathlib import Path
import json
from collections import Counter

data_dir = Path(__file__).resolve().parents[2] / "30-Days-Of-Python-master" / "data"
countries_namespace = {}
exec((data_dir / "countries.py").read_text(encoding="utf-8"), countries_namespace)
countries = countries_namespace["countries"]

countries_with_land = []
for country in countries:
	if "land" in country.lower():
		countries_with_land.append(country)
print("Countries containing 'land':", countries_with_land)

# Reverse the fruit list using a loop.
fruits = ["banana", "orange", "mango", "lemon"]
reversed_fruits = []
for index in range(len(fruits) - 1, -1, -1):
	reversed_fruits.append(fruits[index])
print("Fruits in reverse order:", reversed_fruits)

# Analyze the countries dataset. The repository provides this data as
# countries_data.json (and countries-data.py), rather than countries_data.py.
with (data_dir / "countries_data.json").open(encoding="utf-8") as data_file:
	countries_data = json.load(data_file)

all_languages = set()
language_counts = Counter()
for country_data in countries_data:
	for language in country_data["languages"]:
		all_languages.add(language)
		language_counts[language] += 1

print("Total number of languages:", len(all_languages))
print("Ten most spoken languages:")
for language, country_count in language_counts.most_common(10):
	print(f"{language}: used in {country_count} countries")

most_populated_countries = sorted(
	countries_data,
	key=lambda country_data: country_data["population"],
	reverse=True,
)[:10]
print("Ten most populated countries:")
for country_data in most_populated_countries:
	print(f"{country_data['name']}: {country_data['population']:,}")
