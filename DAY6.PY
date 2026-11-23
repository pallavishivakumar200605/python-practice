#Basic While Loop

#Example 1: Print numbers from 1 to 5
i = 1

while i <= 5:
    print(i)
    i += 1

#Example 2: Print numbers from 5 to 1
i = 5

while i >= 1:
    print(i)
    i -= 1

#2. Counting Example
#Example 1: Count 1 to 10
count = 1

while count <= 10:
    print("Count:", count)
    count += 1

#Example 2: Print multiplication table of 2
i = 1

while i <= 10:
    print("2 x", i, "=", 2 * i)
    i += 1


#3. Avoiding Infinite Loops
#Example 1: Correct increment
i = 1

while i <= 5:
    print(i)
    i += 1

#Example 2: Correct decrement
i = 10

while i > 0:
    print(i)
    i -= 2


#4. Using break
#Example 1: Stop at 5
i = 1

while i <= 10:
    print(i)

    if i == 5:
        break

    i += 1

#Example 2: Stop when number is 3
i = 1

while i <= 5:
    if i == 3:
        break

    print(i)
    i += 1

#5. Using continue
#Example 1: Skip number 3
i = 1

while i <= 5:
    if i == 3:
        i += 1
        continue

    print(i)
    i += 1

#Example 2: Print only even numbers
i = 1

while i <= 10:
    if i % 2 != 0:
        i += 1
        continue

    print(i)
    i += 1


#6. While Loop with User Input
#Example 1: Ask name until correct name is entered
name = ""

while name != "Pallavi":
    name = input("Enter your name: ")

print("Welcome Pallavi!")

#Example 2: Ask a number until user enters 10
number = 0

while number != 10:
    number = int(input("Enter number 10: "))

print("Correct number!")

#7. Real-Life Example – Bus Seat Booking
#Example 1: Bus has 5 seats
seats = 5

while seats > 0:
    print(seats, "seats available")

    booking = input("Book a seat? yes/no: ").lower()

    if booking == "yes":
        seats -= 1
        print("Seat booked!")

    else:
        print("Booking cancelled")
        break

print("Booking system closed")

#Example 2: Ticket booking counter
tickets = 3

while tickets > 0:
    print("Tickets available:", tickets)

    tickets -= 1
    print("Ticket booked")

print("All tickets are booked!")


#8. Nested While Loops
row = 1

while row <= 2:
    col = 1

    while col <= 3:
        print("*", end=" ")
        col += 1

    print()
    row += 1

#Example 2: Print number pattern
row = 1

while row <= 3:
    col = 1

    while col <= row:
        print(col, end=" ")
        col += 1

    print()
    row += 1