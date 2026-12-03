# Python For Loop
"""
The for loop in Python is used to iterate over a sequence (list, turple, string) or other
iterable object.
Iterating over a sequence is called traversal.

for loop syntax:

for val in sequence:
	body of for

Here val is the variable that takes the value of item inside the sequence on each iteration.
Loop continues until we reach the last item in the sequence. The body of the for loop is
separated from the rest of the code using indentation. Below is an example of a for loop
code in Python.
"""
# Program to find sum of all numbers stored in a list.
# List of numbers
num = [3, 4, 5, 6, 2, 7, 9, 7, 11]

# Variable to store the sum
sm = 0

for val in num:
	sm = sm + val

# Print the sum
print("The sum of the numbers in the list is: ", sm)

# The range() function
"""
We can generate a sequence of numbers using the range() function for example range(5) will
generate 0 to 4 (five numbers). We can also specify; start, stop, step size as 
range(start, stop, step size) and step size defaults to 1 if not provided. This function
does not store all values in memory as it would be inefficient, so it remembers the start,
stop and step size as it generated the next number on the go. The list() function would 
help force it to output all the items. Checkout the example code below for practicality.
"""

print(range(10)) # just the range of 10.
print(list(range(10))) # listing all the values in the range of 10.
print(list(range(2,8))) # we are introducing 2 as the start and 8 as the stop. 
print(list(range(2,20,2))) # Here we are introducing 2 as the step size.

"""
The range() function can be used in for loop to iterate through a sequence. When used together
with the len() function it can iterate through a sequence using indexing. Checkout the example
code below.
"""


# Program to iterate through a list through indexing.

# List of music genre
genre = ["pop", "classic", "jazz"]

# Iterate over the list using indexing
for i in range(len(genre)):
	print("I like ", genre[i])

# For loop with else
"""
A for loop can have an optional else block. The else part is executed if the items executed in the
sequence exhaust. A break statement can be used to stop the for loop and in such a case, the else
part is ignored. Here is a program to demonstrate this better.
"""
# Using the else block in a for loop
# List of digits
list_of_digits = [0,1,2,3,4,5,6]

# take input from the user
input_digit = int(input("Enter a digit: "))

# search the input digit in our list
for i in list_of_digits:
	if input_digit == i:
		print("Digit is in the list.")
		break
else:
	print("Digit not found in the list.")
