# Python Statement
"""
Instruction that the interpreter can execute is called a statement. For example,
a = 1 is an assignment instruction. if statement, for statement, while statement
e.t.c. are other types of statemente as well.
"""

# Multi-line Statements
"""
In Python, end of a statement is marked by a new line however, we can extend it
to multple lines by using the continuation character. Below are examples.
"""

a = 1 + 2 + 3 + \
    4 + 5 + 6 + \
    7 + 8 + 9

print(a) 

"""
Now the example above is explicit line continuation, in Python line continuation is 
implied inside of parenthesis (), brackes [] or braces {}. For example, we can
imply the example above as shown below.
"""

a1 = (1 + 2 + 3 +
	4 + 5 + 6 +
	7 + 8 + 9)

print(a1)

"""
In the example above, the parenthesis are doing the continuation implicitly, same case
with [] as shown in the example below.
"""

colors = ['red',
		'blue',
		'green']

print (colors)

"""
We can also put multiple statements in a single line using colons as shown below.
"""

b = 2; c = 3; d = 4

# Python Indentation
"""
To define a block of code in other programming languages such as C, C++ and Java
you will have to use braces {} but in Python, we use indentation. A block of code
(a body of a function, loop etc) starts with the indentation then ends with the
first unindented line. To do this, four whitespaces are used and are preferred 
over tabs. Below is an example using a for loop.
"""

for i in range(1,11):
	print(i)
	if i == 5:
		break

"""
Indentation can be ignored in line continuation, but it is still important to use it
in order to make the code neat and readable, check out the two examples below.
"""

if True:
	print("Hello")
	a = 5

"""and"""

if True: print("Hello"); a = 5

"""
The above two if statements are similar but the first one is cleaner and readable than
the second one even though they are all the same. Incorrect indentation will give you an
IndentationError.
"""

# Python Comments (This is a Python Comment, it is a single line comment because it begins with a #)
"""
Multiple line comments are written inside a pair tripple quatation marks.
Like this one for example, it is a multi-line comment. Now another thing to note
about triple quation marks is that they can be used for multi-line strings,
however, unless they are not docsctrings then they cannot be executed when the
code is run.
"""

# Docstrings
"""
Docstrings stands for documentation strings. It is a string that occurs as the first 
statement in a module, class, function or method definition. We must write what the
function/class does in the docstring. Triple quates are used when writing docstrings.
Below is an example.
"""

def double(num):
	"""This function doubles a number."""
	return 2 * num

"""
Now to use the docstring, you will have to access it as the attribute of the function.
You do that by accessing it as functionname.__doc__ for example.
"""

print(double.__doc__)