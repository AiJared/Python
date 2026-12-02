# Python if...elif...else Nested if statement
"""
These are control flow structures that we use when we need to make decisions
based on certain conditions. The syntax is:
if test expression:
	statement (s)
So here the program evaluates the test expression and only executes the
statement if the test expression is True. In Python, the body of an if
statement starts with an indentation and the first unindented line
marks the end of the if statement. Python interprets non-zero values as
True. None and 0 are interpreted as False. Let's take a loot at an example
program below. This if statement checks if a number entered by the user
is positive or not.
"""

num = float(input("Enter a number: "))
if num > 0:
	print("This is a positive number.")
print("This is always printed.")