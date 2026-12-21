# Day 7: Sets

it_companies = {"Facebook", "Google", "Microsoft", "Apple", "IBM", "Oracle", "Amazon"}
A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}
age = [22, 19, 24, 25, 26, 24, 25, 24]

# Level 1
print("Number of IT companies:", len(it_companies))

it_companies.add("Twitter")
it_companies.update({"Nvidia", "Netflix", "Adobe"})
print("After adding companies:", it_companies)

# Sets have no guaranteed order, so remove a known value.
it_companies.remove("Adobe")
print("After removing Adobe:", it_companies)

# remove(item) raises KeyError if item is absent; discard(item) does nothing.
print("remove() raises KeyError for a missing item; discard() does not.")

# Level 2
print("A union B:", A.union(B))
print("A intersection B:", A.intersection(B))
print("Is A a subset of B?", A.issubset(B))
print("Are A and B disjoint?", A.isdisjoint(B))
print("A union B:", A.union(B))
print("B union A:", B.union(A))
print("Symmetric difference:", A.symmetric_difference(B))

# Preserve the results above before deleting the original sets.
del A
del B

# Level 3
age_set = set(age)
print("Age list:", age)
print("Age set:", age_set)
print("List length:", len(age))
print("Set length:", len(age_set))
print("The list is longer because it includes repeated ages.")

# String: ordered, immutable sequence of characters.
# List: ordered, mutable sequence; duplicates are allowed.
# Tuple: ordered, immutable sequence; duplicates are allowed.
# Set: mutable collection of unique, hashable elements; it is unordered.

sentence = "I am a teacher and I love to inspire and teach people."
unique_words = set(sentence.replace(".", "").split())
print("Unique words:", unique_words)
print("Number of unique words:", len(unique_words))
