# Q4 - Movies list
movies = ["Pride and Prejudice", "Little Women", "Atonement"]
print("Movies list:", movies)
movies.append("Kim Ji-young: Born 1982")
print("Updated movies list:", movies)

# Q5 - List 1 to 10 and sum
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print("List:", numbers)
total = sum(numbers)
print("Sum of all numbers in the list:", total)

# Q6 - Mixed list
mixed_list = ["Kite", 60, 60.5]
print("Original list:", mixed_list)
mixed_list.pop(0)
print("Modified list:", mixed_list)

# Q7 - Days tuple
days = ("Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday")
print("Weekdays:", days)
print("Third day:", days[2])

# Q8 - Colors tuple
colors = ("Blue", "Pink", "Yellow", "Brown")
print("Colors:", colors)
check = "Yellow" in colors
print("Is Yellow present?", check)

# Q9 - Book dictionary
book = {
    "title": "Atomic Habits",
    "author": "James Clear",
    "year": 2018
}
print("Original book details:", book)
book["year"] = 2020
print("Updated book details:", book)

# Q10 - Fruits dictionary
fruits = {
    "Apple": "Red",
    "Banana": "Yellow"
}
print("Original fruit colors:", fruits)
fruits["Watermelon"] = "Green"
print("Updated fruit colors:", fruits)

# Q11 - Population dictionary
population = {
    "Kathmandu": 1500000,
    "Pokhara": 500000,
    "Butwal": 300000,
    "Jhapa": 1000000
}
print("Original population:", population)
population.pop("Butwal")
print("Updated population:", population)