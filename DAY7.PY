cities = ["Bengaluru", "Mysuru", "Hubballi", "Mangaluru"]
for city in cities:
    print(city)

# Using range() with for Loops
for i in range(1, 11):
    print(i)

#Example: Counting by 2s from 1 to 10
for i in range(1, 11, 2):
    print(i)

#Looping Over Strings
name = "Karnataka"
for letter in name:
    print(letter)

#Nested for Loops
for i in range(1, 6):
    for j in range(1, 6):
        print(f"{i} x {j} = {i * j}")
    print() 

#Using break in a for Loop
cities = ["Bengaluru", "Mysuru", "Hubballi", "Mangaluru"]
for city in cities:
    if city == "Hubballi":
        print(f"Found {city}!")
        break
    print(city)

#Using continue in a for Loop
cities = ["Bengaluru", "Mysuru", "Hubballi", "Mangaluru"]
for city in cities:
    if city == "Hubballi":
        continue
    print(city)

#Looping Through a List with enumerate()
cities = ["Bengaluru", "Mysuru", "Hubballi", "Mangaluru"]
for index, city in enumerate(cities):
    print(f"City {index + 1}: {city}")


# Using else with for Loop
for city in cities:
    print(city)
else:
    print("No more cities!")




# Real-Life Example: Distributing Laddus
laddus = 5
friends = ["Rahul", "Sneha", "Aman", "Priya"]

for friend in friends:
    if laddus > 0:
        print(f"{friend} gets a laddu!")
        laddus -= 1
    else:
        print("No laddus left!")



#1. Multiples of 3
for i in range(3, 31, 3):
    print(i)

#2. Sum of First 10 Numbers
sum = 0

for i in range(1, 11):
    sum = sum + i

print("Sum =", sum)

#3. Print Your Name Letter by Letter
name = input("Enter your name: ")

for i in name:
    print(i)

#4. Count Vowels in a String
text = input("Enter a string: ")

count = 0

for i in text:
    if i in "aeiouAEIOU":
        count = count + 1

print("Number of vowels:", count)
