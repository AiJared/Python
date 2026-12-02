# Python if...elif...else Nested if statement
# Python if...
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

"""
Note that the user enters a number and since input takes values as string
we have to convert it to a floating point. Now the expression checks if
that number is positive or not, if True, the statement is executed if False
then it is not executed. The external print statement is always executed because
it is outside the if statement.
"""

# Python if...else...
"""
if test expression:
	body of if
else:
	body of else

As you can see in the syntax above, the if statement begins by evaluating the
test expression, if it is True, the body of if will be executed, if it is 
False, the body of else is the one that will be executed. Both bodies are
indented separately. Let us take a look at an example code below.
"""

num = float(input("Please enter a number: "))
if num >= 0:
	print("This is a positive number.")
else:
	print("This is a negative number.")

"""
Here again it is straightforward, in the example above, if a user enters a number
5, the body of if is executed since it is True and the body of else is skipped.
If the user enters -2, the body of if is False and gets skipped, the body of
else is True and gets executed.
"""

# Python if...elif...else
"""
Syntax is:
if test expression:
	body of if
elif test expression:
	body of elif
else:
	body of else

The elif is short for else if. It allows us to check multiple expressions. If the body
of is True it is executed and the rest are skipped if it is not, then the next elif
expression is check and so on. If all expressions are False then the body of else
is executed. We can have many elif expressions but only one else block. Only one if
...elif expression gets executed no matter how many it has. Let's take a look at 
an example code below.
"""

num = float(input("Please enter any number: "))
if num > 0:
	print("This is a positive number.")
elif num == 0:
	print("This is a zero.")
else:
	print("This is a negative number.")

# Python Nested if statements
"""
It is possible to have if...elif...else statements inside another if...elif...else statement.
In computer programming we call this nesting. The different levels of nesting are shown by
the indentation. This can be confusing so it if possible to avoid them altogether it would
be a good idea. Let us try to do the program above in a nested form and see how it looks
like.
"""

num = float(input("Please enter any number: "))
if num >= 0:
	if num == 0:
		print("The number is Zero.")
	else:
		print("The number is positive.")
else:
	print("The number is negative.")

"""
Something strange happens here, we start by checking the inner expression as we move out.
If the inner expression is True, it will be executed, if not the next outermost is checkec
and so forth. Notice the very last else, it is executed if all the expressions are False.
"""