"""Solutions for Day 12 random-generation exercises."""

import random
import secrets
import string


def random_user_id() -> str:
	"""Return a secure random six-character user ID."""
	characters = string.ascii_letters + string.digits
	return "".join(secrets.choice(characters) for _ in range(6))


def user_id_gen_by_user() -> list[str]:
	"""Prompt for ID length and quantity, then return that many IDs."""
	try:
		character_count = int(input("Enter the number of characters per ID: "))
		id_count = int(input("Enter the number of IDs to generate: "))
	except ValueError as error:
		raise ValueError("Please enter whole numbers.") from error
	if character_count < 1 or id_count < 0:
		raise ValueError("Character count must be positive and ID count non-negative.")
	characters = string.ascii_letters + string.digits
	return [
		"".join(secrets.choice(characters) for _ in range(character_count))
		for _ in range(id_count)
	]


def rgb_color_gen() -> str:
	"""Return one random RGB color string."""
	red, green, blue = (random.randint(0, 255) for _ in range(3))
	return f"rgb({red},{green},{blue})"


def list_of_hexa_colors(count: int) -> list[str]:
	"""Return count random six-digit hexadecimal colors."""
	if count < 0:
		raise ValueError("Color count cannot be negative.")
	return ["#" + secrets.token_hex(3) for _ in range(count)]


def list_of_rgb_colors(count: int) -> list[str]:
	"""Return count random RGB color strings."""
	if count < 0:
		raise ValueError("Color count cannot be negative.")
	return [rgb_color_gen() for _ in range(count)]


def generate_colors(color_type: str, count: int) -> list[str]:
	"""Generate count colors in 'hexa' or 'rgb' format."""
	if color_type.lower() == "hexa":
		return list_of_hexa_colors(count)
	if color_type.lower() == "rgb":
		return list_of_rgb_colors(count)
	raise ValueError("color_type must be either 'hexa' or 'rgb'.")


def shuffle_list(items: list[object]) -> list[object]:
	"""Return a shuffled copy of items without changing the original list."""
	shuffled_items = items.copy()
	random.shuffle(shuffled_items)
	return shuffled_items


def unique_random_numbers() -> list[int]:
	"""Return seven unique random numbers from 0 through 9."""
	return random.sample(range(10), 7)


if __name__ == "__main__":
	print("Random user ID:", random_user_id())
	print("RGB color:", rgb_color_gen())
	print("Hex colors:", generate_colors("hexa", 3))
	print("RGB colors:", generate_colors("rgb", 3))
	print("Shuffled list:", shuffle_list([1, 2, 3, 4, 5]))
	print("Seven unique digits:", unique_random_numbers())
