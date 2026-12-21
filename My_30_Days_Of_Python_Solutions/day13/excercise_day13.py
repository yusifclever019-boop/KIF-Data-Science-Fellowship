"""Solutions for Day 13 list-comprehension exercises."""

# Keep only negative numbers and zero.
numbers = [-4, -3, -2, -1, 0, 2, 4, 6]
negative_and_zero = [number for number in numbers if number <= 0]
print("Negative numbers and zero:", negative_and_zero)

# Flatten a list of lists.
list_of_lists = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flattened_numbers = [number for row in list_of_lists for number in row]
print("Flattened numbers:", flattened_numbers)

# Build tuples containing n and its powers from 0 through 5.
powers = [
	(number, *(number**power for power in range(6)))
	for number in range(11)
]
print("Number and powers:", powers)

# Transform country and city pairs into uppercase lists with abbreviations.
countries = [[("Finland", "Helsinki")], [("Sweden", "Stockholm")], [("Norway", "Oslo")]]
country_city_lists = [
	[country.upper(), country[:3].upper(), city.upper()]
	for [(country, city)] in countries
]
print("Countries and cities:", country_city_lists)

# Transform the same data into dictionaries.
country_city_dicts = [
	{"country": country.upper(), "city": city.upper()}
	for [(country, city)] in countries
]
print("Country-city dictionaries:", country_city_dicts)

# Join first and last names.
names = [
	[("Asabeneh", "Yetayeh")],
	[("David", "Smith")],
	[("Donald", "Trump")],
	[("Bill", "Gates")],
]
full_names = [f"{first} {last}" for [(first, last)] in names]
print("Full names:", full_names)

# Lambda helpers for y = mx + b. Given two points, slope() computes m;
# y_intercept() computes b from one point and a known slope.
slope = lambda x1, y1, x2, y2: (y2 - y1) / (x2 - x1)
y_intercept = lambda x, y, m: y - m * x
print("Slope through (1, 2) and (3, 6):", slope(1, 2, 3, 6))
print("Y-intercept from (1, 2) with slope 2:", y_intercept(1, 2, 2))
