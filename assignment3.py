PYTHON PROGRAMMING ASSIGNMENT

1. DATA TYPES

Q1. Find the data type of every value in a mixed list.

Code:
data = [10, 20.5, "Hello", True, [1, 2]]

for value in data:
    print(value, ":", type(value).__name__)

Output:
10 : int
20.5 : float
Hello : str
True : bool
[1, 2] : list


Q2. Convert a nested list into a tuple of tuples.

Code:
nested_list = [[1, 2], [3, 4], [5, 6]]
result = tuple(tuple(i) for i in nested_list)
print(result)

Output:
((1, 2), (3, 4), (5, 6))


Q3. Remove all duplicate values from a mixed list while preserving the original order.

Code:
data = [10, "Python", 20, "Python", 10, 30]
result = []

for i in data:
    if i not in result:
        result.append(i)

print(result)

Output:
[10, 'Python', 20, 30]


2. OPERATORS

Q1. Check whether a number is a power of 2 using operators.

Code:
n = 16

if n > 0 and (n & (n - 1)) == 0:
    print("Power of 2")
else:
    print("Not a power of 2")

Output:
Power of 2


Q2. Swap two numbers using bitwise XOR.

Code:
a = 5
b = 9

a = a ^ b
b = a ^ b
a = a ^ b

print("a =", a)
print("b =", b)

Output:
a = 9
b = 5


Q3. Find whether a number is divisible by both 4 and 6 using logical operators.

Code:
n = 24

if n % 4 == 0 and n % 6 == 0:
    print("Divisible by both 4 and 6")
else:
    print("Not divisible")

Output:
Divisible by both 4 and 6


Q4. Calculate the total electricity bill using different unit rates.

Code:
units = 250

if units <= 100:
    bill = units * 1.5
elif units <= 200:
    bill = 100 * 1.5 + (units - 100) * 2.5
else:
    bill = 100 * 1.5 + 100 * 2.5 + (units - 200) * 4

print("Electricity Bill:", bill)

Output:
Electricity Bill: 600.0


3. CONDITIONAL STATEMENTS

Q1. Check whether three sides can form a triangle.

Code:
a = 5
b = 6
c = 7

if a + b > c and a + c > b and b + c > a:
    print("Valid Triangle")
else:
    print("Invalid Triangle")

Output:
Valid Triangle


Q2. Determine the type of triangle (Equilateral, Isosceles, Scalene).

Code:
a = 5
b = 5
c = 5

if a + b <= c or a + c <= b or b + c <= a:
    print("Invalid Triangle")
elif a == b == c:
    print("Equilateral Triangle")
elif a == b or b == c or a == c:
    print("Isosceles Triangle")
else:
    print("Scalene Triangle")

Output:
Equilateral Triangle


Q3. Create a simple ATM menu (Withdraw, Deposit, Balance).

Code:
balance = 5000

print("1. Withdraw")
print("2. Deposit")
print("3. Balance")

choice = 1

if choice == 1:
    amount = 1000
    if amount <= balance:
        balance -= amount
        print("Withdraw Successful")
        print("Balance:", balance)
    else:
        print("Insufficient Balance")

elif choice == 2:
    amount = 1000
    balance += amount
    print("Deposit Successful")
    print("Balance:", balance)

elif choice == 3:
    print("Balance:", balance)

else:
    print("Invalid Choice")

Output:
1. Withdraw
2. Deposit
3. Balance
Withdraw Successful
Balance: 4000


Q4. Calculate income tax based on different tax slabs.

Code:
income = 700000
tax = 0

if income <= 250000:
    tax = 0
elif income <= 500000:
    tax = (income - 250000) * 0.05
elif income <= 1000000:
    tax = 250000 * 0.05 + (income - 500000) * 0.20
else:
    tax = 250000 * 0.05 + 500000 * 0.20 + (income - 1000000) * 0.30

print("Income Tax:", tax)

Output:
Income Tax: 62500.0


Q5. Create a menu-driven calculator using if-elif.

Code:
a = 10
b = 5

print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

choice = 1

if choice == 1:
    print("Result:", a + b)
elif choice == 2:
    print("Result:", a - b)
elif choice == 3:
    print("Result:", a * b)
elif choice == 4:
    print("Result:", a / b)
else:
    print("Invalid Choice")

Output:
1. Addition
2. Subtraction
3. Multiplication
4. Division
Result: 15


4. LOOPS

Q1. Print all prime numbers between 1 and n.

Code:
n = 20

for num in range(2, n + 1):
    prime = True

    for i in range(2, num):
        if num % i == 0:
            prime = False
            break

    if prime:
        print(num, end=" ")

Output:
2 3 5 7 11 13 17 19


Q2. Find the factorial of a number using a loop.

Code:
n = 5
fact = 1

for i in range(1, n + 1):
    fact = fact * i

print("Factorial:", fact)

Output:
Factorial: 120


Q3. Print the Fibonacci series up to n terms.

Code:
n = 8
a = 0
b = 1

for i in range(n):
    print(a, end=" ")
    a, b = b, a + b

Output:
0 1 1 2 3 5 8 13


Q4. Check whether a number is an Armstrong number.

Code:
n = 153
temp = n
total = 0
power = len(str(n))

while temp > 0:
    digit = temp % 10
    total += digit ** power
    temp //= 10

if total == n:
    print("Armstrong Number")
else:
    print("Not an Armstrong Number")

Output:
Armstrong Number


Q5. Reverse a number and check if it is a palindrome.

Code:
n = 12321
temp = n
reverse = 0

while temp > 0:
    digit = temp % 10
    reverse = reverse * 10 + digit
    temp //= 10

print("Reverse:", reverse)

if n == reverse:
    print("Palindrome")
else:
    print("Not Palindrome")

Output:
Reverse: 12321
Palindrome


Q6. Find the Greatest Common Divisor (GCD) of two numbers.

Code:
a = 24
b = 36

while b != 0:
    a, b = b, a % b

print("GCD:", a)

Output:
GCD: 12


5. FUNCTIONS

Q1. Write a function to check if a string is a palindrome.

Code:
def palindrome(s):
    return s == s[::-1]

text = "madam"

if palindrome(text):
    print("Palindrome")
else:
    print("Not Palindrome")

Output:
Palindrome


Q2. Write a function to count vowels and consonants in a string.

Code:
def count_letters(s):
    vowels = 0
    consonants = 0

    for ch in s.lower():
        if ch.isalpha():
            if ch in "aeiou":
                vowels += 1
            else:
                consonants += 1

    print("Vowels:", vowels)
    print("Consonants:", consonants)

count_letters("Hello")

Output:
Vowels: 2
Consonants: 3


Q3. Create a function to calculate simple and compound interest.

Code:
def interest(p, r, t):
    si = (p * r * t) / 100
    ci = p * (1 + r / 100) ** t - p

    print("Simple Interest:", si)
    print("Compound Interest:", ci)

interest(1000, 10, 2)

Output:
Simple Interest: 200.0
Compound Interest: 210.0


Q4. Write a function to return all factors of a number.

Code:
def factors(n):
    result = []

    for i in range(1, n + 1):
        if n % i == 0:
            result.append(i)

    return result

print("Factors:", factors(12))

Output:
Factors: [1, 2, 3, 4, 6, 12]


Q5. Write a function to find the second-largest number in a list.

Code:
def second_largest(numbers):
    unique = sorted(set(numbers))
    return unique[-2]

data = [10, 20, 5, 15, 25]

print("Second Largest:", second_largest(data))

Output:
Second Largest: 20


6. LISTS

Q1. Merge two lists without duplicates.

Code:
a = [1, 2, 3]
b = [3, 4, 5]

result = []

for i in a + b:
    if i not in result:
        result.append(i)

print(result)

Output:
[1, 2, 3, 4, 5]


Q2. Find the second-largest and second-smallest elements.

Code:
numbers = [10, 20, 5, 15, 25]

unique = sorted(set(numbers))

print("Second Smallest:", unique[1])
print("Second Largest:", unique[-2])

Output:
Second Smallest: 10
Second Largest: 20


Q3. Rotate a list to the left by k positions.

Code:
numbers = [1, 2, 3, 4, 5]
k = 2

k = k % len(numbers)
result = numbers[k:] + numbers[:k]

print(result)

Output:
[3, 4, 5, 1, 2]


Q4. Separate even and odd numbers into two lists.

Code:
numbers = [1, 2, 3, 4, 5, 6]

even = []
odd = []

for i in numbers:
    if i % 2 == 0:
        even.append(i)
    else:
        odd.append(i)

print("Even:", even)
print("Odd:", odd)

Output:
Even: [2, 4, 6]
Odd: [1, 3, 5]


Q5. Find the common elements between two lists.

Code:
a = [1, 2, 3, 4]
b = [3, 4, 5, 6]

common = []

for i in a:
    if i in b:
        common.append(i)

print(common)

Output:
[3, 4]


7. TUPLES & SETS

Q1. Count the frequency of each element in a tuple.

Code:
t = (1, 2, 2, 3, 1, 2)

frequency = {}

for i in t:
    frequency[i] = frequency.get(i, 0) + 1

print(frequency)

Output:
{1: 2, 2: 3, 3: 1}


Q2. Find the union, intersection, and difference of two sets.

Code:
A = {1, 2, 3}
B = {3, 4, 5}

print("Union:", A | B)
print("Intersection:", A & B)
print("Difference:", A - B)

Output:
Union: {1, 2, 3, 4, 5}
Intersection: {3}
Difference: {1, 2}


Q3. Check whether one set is a subset of another.

Code:
A = {1, 2}
B = {1, 2, 3, 4}

print(A.issubset(B))

Output:
True


8. DICTIONARIES

Q1. Count the frequency of words in a sentence.

Code:
sentence = "python is easy and python is useful"

words = sentence.split()
frequency = {}

for word in words:
    frequency[word] = frequency.get(word, 0) + 1

print(frequency)

Output:
{'python': 2, 'is': 2, 'easy': 1, 'and': 1, 'useful': 1}


Q2. Create a dictionary from two lists (keys and values).

Code:
keys = ["name", "age", "city"]
values = ["Asha", 20, "Nashik"]

result = dict(zip(keys, values))

print(result)

Output:
{'name': 'Asha', 'age': 20, 'city': 'Nashik'}


Q3. Sort a dictionary by its values.

Code:
data = {"Asha": 85, "Riya": 70, "Neha": 90}

result = dict(sorted(data.items(), key=lambda x: x[1]))

print(result)

Output:
{'Riya': 70, 'Asha': 85, 'Neha': 90}


9. FILE HANDLING

Q1. Read a text file and count the number of lines, words, and characters.

Code:
with open("sample.txt", "w") as f:
    f.write("Hello Python\nWelcome to VS Code\n")

with open("sample.txt", "r") as f:
    data = f.read()

lines = data.splitlines()
words = data.split()

print("Lines:", len(lines))
print("Words:", len(words))
print("Characters:", len(data))

Output:
Lines: 2
Words: 6
Characters: 33


Q2. Copy only the even-numbered lines from one file to another.

Code:
with open("sample.txt", "r") as f:
    lines = f.readlines()

with open("even.txt", "w") as f:
    for i, line in enumerate(lines, start=1):
        if i % 2 == 0:
            f.write(line)

with open("even.txt", "r") as f:
    print(f.read(), end="")

Output:
Welcome to VS Code


10. EXCEPTION HANDLING

Q1. Handle invalid integer input using try-except.

Code:
try:
    n = int("abc")
    print("Number:", n)

except ValueError:
    print("Invalid Integer Input")

Output:
Invalid Integer Input


Q2. Handle file-not-found errors while reading a file.

Code:
try:
    f = open("unknown.txt", "r")
    print(f.read())

except FileNotFoundError:
    print("File Not Found")

Output:
File Not Found


11. MODULES

Q1. Create a random password generator using the random and string modules.

Code:
import random
import string

characters = string.ascii_letters + string.digits + string.punctuation

password = ""

for i in range(12):
    password += random.choice(characters)

print("Password:", password)

Output:
Password: A random 12-character password

Note: Actual password will be different every time.


Q2. Use the datetime module to calculate the number of days between two dates.

Code:
from datetime import datetime

date1 = datetime(2026, 1, 1)
date2 = datetime(2026, 1, 10)

difference = date2 - date1

print("Number of Days:", difference.days)

Output:
Number of Days: 9


========== ASSIGNMENT COMPLETED ==========