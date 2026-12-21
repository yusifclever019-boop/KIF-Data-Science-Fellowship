"""Solutions for Day 14 higher-order function exercises.

map transforms each item, filter selects matching items, and reduce combines
items into one result. A higher-order function accepts or returns functions;
a closure retains values from its enclosing scope; a decorator wraps a
function to add behavior, usually using a closure.
"""

import ast
from collections import Counter
from functools import reduce
from pathlib import Path
from typing import Any


countries = ["Estonia", "Finland", "Sweden", "Denmark", "Norway", "Iceland"]
names = ["Asabeneh", "Lidiya", "Ermias", "Abraham"]
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]


# Callback functions are defined before being passed to map/filter/reduce.
def uppercase(text: str) -> str:
	return text.upper()


def square(number: int) -> int:
	return number**2


def contains_land(country: str) -> bool:
	return "land" in country.lower()


def has_six_characters(country: str) -> bool:
	return len(country) == 6


def has_six_or_more_characters(country: str) -> bool:
	return len(country) >= 6


def starts_with_e(country: str) -> bool:
	return country.startswith("E")


def add_numbers(total: int, number: int) -> int:
	return total + number


def append_country(sentence: str, country: str) -> str:
	if not sentence:
		return country
	return f"{sentence}, {country}"


def get_string_lists(items: list[object]) -> list[str]:
	"""Return only string items from a list."""
	return [item for item in items if isinstance(item, str)]


def categorize_countries(patterns: str | list[str]) -> list[str]:
	"""Return repository country names containing any requested pattern."""
	if isinstance(patterns, str):
		patterns = [patterns]
	needles = [pattern.lower() for pattern in patterns]
	return [
		country
		for country in _load_country_names()
		if any(pattern in country.lower() for pattern in needles)
	]


def count_countries_by_first_letter() -> dict[str, int]:
	"""Count countries grouped by their initial letter."""
	return dict(Counter(country[0].upper() for country in _load_country_names() if country))


def get_first_ten_countries() -> list[str]:
	"""Return the first ten country names from the data file."""
	return _load_country_names()[:10]


def get_last_ten_countries() -> list[str]:
	"""Return the last ten country names from the data file."""
	return _load_country_names()[-10:]


def _data_directory() -> Path:
	return Path(__file__).resolve().parents[2] / "30-Days-Of-Python-master" / "data"


def _read_assignment_list(path: Path, assignment_name: str | None = None) -> list[Any]:
	"""Safely read a Python literal list, optionally from a named assignment."""
	tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
	for node in tree.body:
		if isinstance(node, ast.Expr):
			value_node = node.value
		elif isinstance(node, ast.Assign) and (
			assignment_name is None
			or any(
				isinstance(target, ast.Name) and target.id == assignment_name
				for target in node.targets
			)
		):
			value_node = node.value
		else:
			continue
		try:
			value = ast.literal_eval(value_node)
		except (ValueError, TypeError):
			continue
		if isinstance(value, list):
			return value
	raise ValueError(f"No literal list found in {path}")


def _load_country_names() -> list[str]:
	values = _read_assignment_list(_data_directory() / "countries.py", "countries")
	return [country for country in values if isinstance(country, str)]


def _load_countries_data() -> list[dict[str, Any]]:
	values = _read_assignment_list(_data_directory() / "countries-data.py")
	return [country for country in values if isinstance(country, dict)]


def sort_countries_by_name() -> list[dict[str, Any]]:
	"""Return country records sorted alphabetically by country name."""
	return sorted(_load_countries_data(), key=lambda item: item["name"])


def sort_countries_by_capital() -> list[dict[str, Any]]:
	"""Return country records sorted alphabetically by capital."""
	return sorted(_load_countries_data(), key=lambda item: item["capital"])


def sort_countries_by_population() -> list[dict[str, Any]]:
	"""Return country records sorted by population, ascending."""
	return sorted(_load_countries_data(), key=lambda item: item["population"])


def most_spoken_languages(count: int = 10) -> list[dict[str, str | int]]:
	"""Return the most widely spoken languages, ranked by country count."""
	if count < 0:
		raise ValueError("Count cannot be negative.")
	language_counts: Counter[str] = Counter()
	for country in _load_countries_data():
		language_counts.update(country.get("languages", []))
	return [
		{"language": language, "count": total}
		for language, total in language_counts.most_common(count)
	]


def most_populated_countries(count: int = 10) -> list[dict[str, str | int]]:
	"""Return countries ranked by population, most populated first."""
	if count < 0:
		raise ValueError("Count cannot be negative.")
	return [
		{"country": country["name"], "population": country["population"]}
		for country in sorted(
			_load_countries_data(),
			key=lambda item: item["population"],
			reverse=True,
		)[:count]
	]


def main() -> None:
	"""Print exercise examples and results."""
	print("Countries:")
	for country in countries:
		print(country)
	print("Names:")
	for name in names:
		print(name)
	print("Numbers:")
	for number in numbers:
		print(number)

	print("Uppercase countries:", list(map(uppercase, countries)))
	print("Squared numbers:", list(map(square, numbers)))
	print("Uppercase names:", list(map(uppercase, names)))
	print("Countries containing land:", list(filter(contains_land, countries)))
	print("Countries with six characters:", list(filter(has_six_characters, countries)))
	print("Countries with six or more characters:", list(filter(has_six_or_more_characters, countries)))
	print("Countries starting with E:", list(filter(starts_with_e, countries)))
	chained = reduce(add_numbers, map(square, filter(lambda number: number % 2 == 0, numbers)))
	print("Chained even squares sum:", chained)
	print("Sum of numbers:", reduce(add_numbers, numbers, 0))
	country_sentence = reduce(append_country, countries[:-1])
	print(f"{country_sentence}, and {countries[-1]} are north European countries")
	print("String items:", get_string_lists([1, "one", 2, "two"]))
	print("Land-pattern countries:", categorize_countries("land"))
	print("Countries by initial:", count_countries_by_first_letter())
	print("First ten countries:", get_first_ten_countries())
	print("Last ten countries:", get_last_ten_countries())
	print("Countries by name:", [item["name"] for item in sort_countries_by_name()][:5])
	print("Countries by capital:", [item["name"] for item in sort_countries_by_capital()][:5])
	print("Countries by population:", [item["name"] for item in sort_countries_by_population()][:5])
	print("Top languages:", most_spoken_languages())
	print("Top populated countries:", most_populated_countries())


if __name__ == "__main__":
	main()
