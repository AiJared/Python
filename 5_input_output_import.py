"""
Python language provided some readily available functions for us to use.
Some of these functions such as input() and print can be used directly
to input and output respectively.

Let's begin by taking a look at the output function first.
"""

# Output
"""
The print() function can be used to output data to an output device,
a screen. We can output to a file as we will see later.
"""

print("This sentence is output to the screen.")

num1 = 5
print("The value of a is", num1)

"""
In the second example we can see that a space is added between the string and the 
variable. This is by default but we can change it if we need to customize on how
that looks like. Here is how the actual print syntax looks like;

print(*objects, sep=' ', end='\n', file=sys.stdout, flash=False)

Now objects is the actual value(s) to be printed, sep is the separator between
values it defaults into a space character, end is printed after printing all
values, it defaults into a new line and file is where the objects are printed,
it defaults to sys.stdout(screen). Let's look at some examples to illustrate
this practically.
"""

print(1,2,3,4)
print(1,2,3,4, sep="*")
print(1,2,3,4, sep="#", end="@")
print("\n")
print("Jared made over a million dollars net profit in just 6 months.", True)

# Output Formatting
"""
Sometimes we would like to format our output to make it look attractive. We can
achieve that by using the str.format() method. It is visible to any string object.
"""

x = 5; y = 10
print("The value of x is {} and the valye of y is {}".format(x,y))

"""
Here, the curly braces are placeholders. We can specify the order in which it is 
printed by using numbers (tuple index). Here are some examples.
"""

print("I love {0} and {1}".format("bread", "butter"))
print("I love {1} and {0}".format("bread", "butter"))

"""
We can even use keyword arguments to format the string.
Checkout the example below.
"""

print("Hello {name}, {greetings}.".format(name="Jared", greetings="Good morning"))

"""
We can even format strings in the old sprintf used in C programming language.
We use the % operator to achieve this.
"""

x = 12.3456789
print("The value of x is %3.2f" %x)
print("The value of x is %3.4f" %x)

# Input

"""
Up until now our progragrs have been static. We have had to hardcode values
inside the code but for flexibility we can have the user enter the values themselves.
To achieve that in Python we use the input() function. The syntax is this simple;
input([prompt]) where prompt is the string we wish to display on the screen.
It is optional.
"""

num2 = input("Enter a number: ")

"""
You will notice here that the number we have entered is a string, we can convert it
into an int or float if we wish to.
"""

print(int(num2))
print(float(num2))

"""
The same operation can be carried out using evaluation but it takes it further.
It can evaluate even expressions provided the value is a string check
this out.
"""

print(eval("2+3"))

# Import
"""
When a python program grows bigger it is important to break it into modules. A module
is a file containing python  definitions and statements. Simply put a python file,
it ends with an extension .py.

Definitions inside one module can be imported inside another module or the interactive
interpreter in Python. We use the import keyword to do this check out the examples
below.
"""

import math
print(math.pi)

"""
Now all the definitions of the math module are available to our scope. We can as well
import specific attributes functions only using the from keyword.
"""

from math import pi
print(pi)

"""
While importing, Python looks at several places defined in sys.path. It is a list of
directory locations.
"""

import sys
print(sys.path)

"""
We can add our own location to this list as well.
"""