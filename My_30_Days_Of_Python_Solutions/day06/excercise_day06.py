"""Solutions for Day 6 tuple exercises."""

# Level 1
empty_tuple = ()

brothers = ("Ethan", "Noah")
sisters = ("Olivia", "Mia")
siblings = brothers + sisters
print("Siblings:", siblings)
print("Number of siblings:", len(siblings))

father = "James"
mother = "Sophia"
family_members = siblings + (father, mother)

# Level 2
*siblings, father, mother = family_members
print("Unpacked siblings:", siblings)
print("Parents:", father, "and", mother)

fruits = ("apple", "banana", "orange", "mango")
vegetables = ("carrot", "broccoli", "spinach", "pepper")
animal_products = ("milk", "cheese", "eggs", "yogurt")
food_stuff_tp = fruits + vegetables + animal_products
food_stuff_lt = list(food_stuff_tp)

middle_start = (len(food_stuff_lt) - 1) // 2
middle_end = len(food_stuff_lt) // 2 + 1
print("Middle food item(s):", food_stuff_lt[middle_start:middle_end])
print("First three foods:", food_stuff_lt[:3])
print("Last three foods:", food_stuff_lt[-3:])

del food_stuff_tp

nordic_countries = ("Denmark", "Finland", "Iceland", "Norway", "Sweden")
print("Is Estonia a Nordic country?", "Estonia" in nordic_countries)
print("Is Iceland a Nordic country?", "Iceland" in nordic_countries)
