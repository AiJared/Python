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