"""Solutions for Day 11 function exercises."""

import ast
from collections.abc import Iterable
from collections import Counter
from functools import lru_cache
from keyword import iskeyword
from math import fsum, pi, sqrt
from numbers import Real
from pathlib import Path


def add_two_numbers(a: Real, b: Real) -> Real:
	"""Return the sum of two numbers."""
	return a + b


def area_of_circle(radius: Real) -> float:
	"""Return the area of a circle with the given radius."""
	if radius < 0:
		raise ValueError("Radius cannot be negative.")
	return pi * radius * radius


def add_all_nums(*args: Real) -> Real:
	"""Sum any number of numeric arguments, rejecting non-numeric values."""
	if any(not isinstance(value, Real) or isinstance(value, bool) for value in args):
		raise TypeError("All arguments must be numbers.")
	return sum(args)


def convert_celsius_to_fahrenheit(celsius: Real) -> float:
	"""Convert a Celsius temperature to Fahrenheit."""
	return (celsius * 9 / 5) + 32


def check_season(month: str) -> str:
	"""Return the season for a month name, or raise for an invalid month."""
	month_name = month.strip().lower()
	seasons = {
		"Autumn": {"september", "october", "november"},
		"Winter": {"december", "january", "february"},
		"Spring": {"march", "april", "may"},
		"Summer": {"june", "july", "august"},
	}
	for season, months in seasons.items():
		if month_name in months:
			return season
	raise ValueError(f"Unknown month: {month}")


def calculate_slope(x1: Real, y1: Real, x2: Real, y2: Real) -> float:
	"""Calculate the slope between two points; vertical lines have undefined slope."""
	if x2 == x1:
		raise ValueError("Slope is undefined for a vertical line.")
	return (y2 - y1) / (x2 - x1)


def solve_quadratic_eqn(a: Real, b: Real, c: Real) -> tuple[complex, ...]:
	"""Return the real or complex roots of ax² + bx + c = 0."""
	if a == 0:
		if b == 0:
			if c == 0:
				raise ValueError("The equation has infinitely many solutions.")
			raise ValueError("The equation has no solution.")
		return (complex(-c / b),)
	discriminant = b * b - 4 * a * c
	if discriminant >= 0:
		root = sqrt(discriminant)
		return (complex((-b + root) / (2 * a)), complex((-b - root) / (2 * a)))
	root = sqrt(-discriminant)
	return (
		complex(-b / (2 * a), root / (2 * a)),
		complex(-b / (2 * a), -root / (2 * a)),
	)


def print_list(items: Iterable[object]) -> None:
	"""Print each item from an iterable on its own line."""
	for item in items:
		print(item)


def reverse_list(items: list[object]) -> list[object]:
	"""Return a reversed copy of a list using a loop."""
	reversed_items = []
	for index in range(len(items) - 1, -1, -1):
		reversed_items.append(items[index])
	return reversed_items


def capitalize_list_items(items: list[str]) -> list[str]:
	"""Return a new list with each string capitalized."""
	return [item.capitalize() for item in items]


def add_item(items: list[object], item: object) -> list[object]:
	"""Return a copy of the list with item appended."""
	return [*items, item]


def remove_item(items: list[object], item: object) -> list[object]:
	"""Return a copy with the first matching item removed, if present."""
	updated_items = items.copy()
	if item in updated_items:
		updated_items.remove(item)
	return updated_items


def sum_of_numbers(number: int) -> int:
	"""Return the sum of all integers from 1 through number (inclusive)."""
	if number < 0:
		raise ValueError("Number must be non-negative.")
	return sum(range(1, number + 1))


def sum_of_odds(number: int) -> int:
	"""Return the sum of odd integers from 1 through number (inclusive)."""
	if number < 0:
		raise ValueError("Number must be non-negative.")
	return sum(value for value in range(1, number + 1) if value % 2 == 1)


def sum_of_even(number: int) -> int:
	"""Return the sum of even integers from 1 through number (inclusive)."""
	if number < 0:
		raise ValueError("Number must be non-negative.")
	return sum(value for value in range(1, number + 1) if value % 2 == 0)


def evens_and_odds(number: int) -> None:
	"""Print even and odd counts from 0 through number, inclusive."""
	if not isinstance(number, int) or isinstance(number, bool) or number < 0:
		raise ValueError("Number must be a non-negative integer.")
	evens = sum(value % 2 == 0 for value in range(number + 1))
	odds = sum(value % 2 != 0 for value in range(number + 1))
	print(f"The number of odds are {odds}.")
	print(f"The number of evens are {evens}.")


def factorial(number: int) -> int:
	"""Return the factorial of a non-negative whole number."""
	if not isinstance(number, int) or isinstance(number, bool) or number < 0:
		raise ValueError("Factorial requires a non-negative whole number.")
	result = 1
	for value in range(2, number + 1):
		result *= value
	return result


def is_empty(value: object) -> bool:
	"""Return whether a sized value has no elements."""
	try:
		return len(value) == 0  # type: ignore[arg-type]
	except TypeError:
		return False


def _numeric_values(values: list[Real]) -> list[Real]:
	if not values:
		raise ValueError("Cannot calculate statistics for an empty list.")
	if any(not isinstance(value, Real) or isinstance(value, bool) for value in values):
		raise TypeError("All values must be numbers.")
	return values


def calculate_mean(values: list[Real]) -> float:
	"""Return the arithmetic mean of a non-empty numeric list."""
	numbers = _numeric_values(values)
	return fsum(numbers) / len(numbers)


def calculate_median(values: list[Real]) -> Real | float:
	"""Return the median of a non-empty numeric list."""
	numbers = sorted(_numeric_values(values))
	middle = len(numbers) // 2
	if len(numbers) % 2:
		return numbers[middle]
	return (numbers[middle - 1] + numbers[middle]) / 2


def calculate_mode(values: list[object]) -> object:
	"""Return the first value with the greatest frequency."""
	if not values:
		raise ValueError("Cannot calculate the mode of an empty list.")
	counts = Counter(values)
	return max(counts, key=counts.get)


def calculate_range(values: list[Real]) -> Real:
	"""Return the difference between the largest and smallest values."""
	numbers = _numeric_values(values)
	return max(numbers) - min(numbers)


def calculate_variance(values: list[Real]) -> float:
	"""Return the population variance of a non-empty numeric list."""
	numbers = _numeric_values(values)
	mean = calculate_mean(numbers)
	return fsum((value - mean) ** 2 for value in numbers) / len(numbers)


def calculate_std(values: list[Real]) -> float:
	"""Return the population standard deviation of a numeric list."""
	return sqrt(calculate_variance(values))


def greet(name: str = "Guest") -> None:
	"""Greet a person, using Guest when no name is supplied."""
	print(f"Hello, {name}!")


def show_args(**kwargs: object) -> None:
	"""Print named arguments in the order they were supplied."""
	arguments = ", ".join(f"{name}: {value}" for name, value in kwargs.items())
	print(f"Received: {arguments}")


def is_prime(number: int) -> bool:
	"""Return whether an integer greater than one is prime."""
	if not isinstance(number, int) or isinstance(number, bool) or number < 2:
		return False
	if number % 2 == 0:
		return number == 2
	for divisor in range(3, int(sqrt(number)) + 1, 2):
		if number % divisor == 0:
			return False
	return True


def all_unique(items: list[object]) -> bool:
	"""Return whether every item differs from all preceding items."""
	return all(item not in items[:index] for index, item in enumerate(items))


def all_same_data_type(items: list[object]) -> bool:
	"""Return whether every item has exactly the same type (empty lists pass)."""
	return not items or all(type(item) is type(items[0]) for item in items[1:])


def is_valid_variable(name: str) -> bool:
	"""Return whether name is a valid, non-keyword Python identifier."""
	return isinstance(name, str) and name.isidentifier() and not iskeyword(name)


@lru_cache(maxsize=1)
def _load_countries_data() -> list[dict[str, object]]:
	"""Read the repository's countries-data.py list without importing it."""
	data_path = (
		Path(__file__).resolve().parents[2]
		/ "30-Days-Of-Python-master"
		/ "data"
		/ "countries-data.py"
	)
	with data_path.open(encoding="utf-8") as data_file:
		data = ast.literal_eval(data_file.read())
	if not isinstance(data, list):
		raise ValueError("Countries data must contain a list.")
	return data


def most_spoken_languages(count: int = 10) -> list[dict[str, str | int]]:
	"""Return the top count languages by country occurrences, descending."""
	if not isinstance(count, int) or isinstance(count, bool) or count < 1:
		raise ValueError("Count must be a positive integer.")
	language_counts: Counter[str] = Counter()
	for country in _load_countries_data():
		languages = country.get("languages", [])
		if isinstance(languages, list):
			language_counts.update(language for language in languages if isinstance(language, str))
	return [
		{"language": language, "count": occurrences}
		for language, occurrences in language_counts.most_common(count)
	]


def most_populated_countries(count: int = 10) -> list[dict[str, str | int]]:
	"""Return the top count countries by population, descending."""
	if not isinstance(count, int) or isinstance(count, bool) or count < 1:
		raise ValueError("Count must be a positive integer.")
	countries = [
		{"country": country["name"], "population": country["population"]}
		for country in _load_countries_data()
		if isinstance(country.get("name"), str)
		and isinstance(country.get("population"), int)
	]
	return sorted(countries, key=lambda country: country["population"], reverse=True)[:count]


if __name__ == "__main__":
	print("Reverse:", reverse_list([1, 2, 3, 4, 5]))
	print("Reverse:", reverse_list(["A", "B", "C"]))
	print("Add item:", add_item(["Potato", "Tomato", "Mango", "Milk"], "Meat"))
	print("Remove item:", remove_item(["Potato", "Tomato", "Mango", "Milk"], "Mango"))
	print("Sum 5:", sum_of_numbers(5))
	print("Sum 10:", sum_of_numbers(10))
	print("Sum 100:", sum_of_numbers(100))
	evens_and_odds(100)
	print("Factorial 5:", factorial(5))
	print("Mean:", calculate_mean([1, 2, 3, 4, 5]))
	greet()
	greet("Alice")
	show_args(name="Alice", age=30, city="New York")
	print("Top languages:", most_spoken_languages())
	print("Top populated countries:", most_populated_countries())
