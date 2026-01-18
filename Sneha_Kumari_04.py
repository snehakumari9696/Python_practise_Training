# 1: Create a dictionary of 5 countries and their capitals
countries = {
    "India": "New Delhi",
    "USA": "Washington",
    "France": "Paris",
    "Germany": "Berlin",
    "Italy": "Rome"
}
print("Original dictionary:", countries)

# 2: Access the capital of "India" from the dictionary
print("Capital of India:", countries["India"])

# 3: Add a new key-value pair "Japan": "Tokyo" to the dictionary
countries["Japan"] = "Tokyo"
print("After adding Japan:", countries)

# 4: Update the capital of "USA" from "Washington" to "New York"
countries["USA"] = "New York"
print("After updating USA:", countries)

# 5: Delete the key "France" using del
del countries["France"]
print("After deleting France:", countries)

# 6. Create a dictionary of students and marks. Use .keys() to print all student names.
students_marks = {"Amit": 85, "Neha": 90, "Rahul": 78}
print(students_marks.keys())

# 7. Use .values() to print all marks.
print(students_marks.values())

# 8. Use .items() to print all key-value pairs.
print(students_marks.items())

# 9. Use .get() to access the value of "Rahul" safely (if not found, return "Not Found").
print(students_marks.get("Rahul", "Not Found"))

# 10. Use .update() to add multiple key-value pairs in one step.
students_marks.update({"Priya": 88, "Karan": 92})

# 11. Use .pop(key) to remove "Germany" from the dictionary.
countries.pop("Germany")

# 12. Try popping a non-existing key using .pop() with a default value.
print(countries.pop("Brazil", "Not Found"))

# 13. Use .clear() to remove all elements from the dictionary.
countries.clear()

# 14. Create a dictionary, make a copy using .copy(), and update the copy without affecting the original.
original = {"a": 1, "b": 2}
copy_dict = original.copy()
copy_dict["a"] = 100
print("Original:", original)
print("Copy:", copy_dict)

# 15. Count the frequency of words in a sentence using a dictionary.
sentence = "apple banana apple orange banana apple"
freq = {}
for word in sentence.split():
    freq[word] = freq.get(word, 0) + 1
print(freq)

# 16. Store product names as keys and prices as values. Print products costing more than 100.
products = {"Pen": 10, "Bag": 500, "Notebook": 120, "Pencil": 5}
for product, price in products.items():
    if price > 100:
        print(product)

# 17. Write a program to check if "Apple" exists as a key in a dictionary.
print("Apple" in products)

# 18. Create a dictionary with two keys: "names" and "ages", storing 3 students.
students = {"names": ["Amit", "Neha", "Rahul"], "ages": [20, 22, 19]}

# 19. Print the first student's name and age.
print(students["names"][0], students["ages"][0])

# 20. Add a new student "Priya", 21 to both lists.
students["names"].append("Priya")
students["ages"].append(21)

# 21. Update "Rahul"'s age to 20.
index = students["names"].index("Rahul")
students["ages"][index] = 20

# 22. Remove "Neha" and her age from both lists.
index = students["names"].index("Neha")
students["names"].pop(index)
students["ages"].pop(index)

# 23. Find the student with the maximum age.
max_age = max(students["ages"])
index = students["ages"].index(max_age)
print("Oldest:", students["names"][index])

# 24. Print all students older than 20.
for name, age in zip(students["names"], students["ages"]):
    if age > 20:
        print(name)

# 25. Convert the dictionary of lists into a list of dictionaries.
student_list = [{"name": n, "age": a} for n, a in zip(students["names"], students["ages"])]
print(student_list)

# 26. Convert the dictionary of lists into a Pandas DataFrame (if pandas is available).
import pandas as pd 
df = pd.DataFrame(students)
print(df)

# 27. Sort students by age using the dictionary of lists.
sorted_students = sorted(zip(students["names"], students["ages"]), key=lambda x: x[1])
print(sorted_students)

# 28. Create a list of 3 dictionaries, each containing student "name" and "age".
students_list = [{"name": "Amit", "age": 20}, {"name": "Neha", "age": 22}, {"name": "Rahul", "age": 19}]

# 29. Print the name of the first student.
print(students_list[0]["name"])

# 30. Loop through the list and print all student names.
for student in students_list:
    print(student["name"])

# 31. Add a new dictionary {"name": "Priya", "age": 21} to the list.
students_list.append({"name": "Priya", "age": 21})

# 32. Update "Rahul"'s age to 20.
for student in students_list:
    if student["name"] == "Rahul":
        student["age"] = 20

# 33. Remove "Neha" from the list.
students_list = [s for s in students_list if s["name"] != "Neha"]

# 34. Find the oldest student from the list.
oldest = max(students_list, key=lambda x: x["age"])
print("Oldest:", oldest)

# 35. Print all students whose age is greater than 20.
for student in students_list:
    if student["age"] > 20:
        print(student)

# 36. Convert this list of dictionaries into just a list of names.
names = [s["name"] for s in students_list]
print(names)

# 37. Sort the list of dictionaries by age.
students_list.sort(key=lambda x: x["age"])
print(students_list)

# 38. Use .copy() to create a copy of a set and modify the copy.
s1 = {1, 2, 3}
s2 = s1.copy()
s2.add(4)
print("Original:", s1)
print("Copy:", s2)

# 39. Use .clear() to empty a set.
s1.clear()
print(s1)

# 40. Convert a list with duplicates into a set to remove duplicates.
lst = [1, 2, 2, 3, 3, 3]
unique = set(lst)
print(unique)

# 41. Write a program to find all unique characters in a string using a set.
string = "hello world"
unique_chars = set(string)
print(unique_chars)

# 42. Given two lists of students (cricket and football), find students who play both sports (intersection).
cricket = {"Amit", "Neha", "Rahul"}
football = {"Rahul", "Priya"}
print(cricket & football)

# 43. Given two lists of students, find students who play only cricket (difference).
print(cricket - football)

# 44. Take a sentence as input and print all unique words using a set.
sentence = "this is a test this is only a test"
unique_words = set(sentence.split())
print(unique_words)

# 45. Write a program to check if two sets are equal (ignoring order).
set1 = {1, 2, 3}
set2 = {3, 2, 1}
print(set1 == set2)

# 46. Create two sets and check if they have at least one element in common (hint: use intersection).
a = {1, 2, 3}
b = {3, 4, 5}
print(bool(a & b))

# 47. Write a program to find the number of unique elements in a list using a set.
lst = [1, 2, 2, 3, 4, 4, 5]
print(len(set(lst)))