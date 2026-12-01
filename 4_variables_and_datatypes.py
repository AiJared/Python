# Python Variable
"""
A variable is a location in memory used to store some data (value).
They are given unique names to differentiate them in different
memory locations. The rules for writing a variable name are the same
us those for writing an identifier.
Now in Python we don't need to declare a variable name, all we need to
do is asign a value to it. We don't need to declare a type because it is
handled internally based on the value we assign to it.
"""

# Variable Assignment
"""
We use the single equals sign (=) as the assignment operator. Any type of
value can be assigned to any valid variable, check out the examples below.
"""

a = 5
b = 5.2,
c = "Hello"

"""
As you can see in the example above, 5 is an integer assigned to the variable
a, 5.2 is a floating point and c is a string (a sequence of characters) 
assigned to variables b and c respectively.
"""

# Multiple Assignments
"""
In Python, multiple assignments can be made in a single line and still work.
Checkout the example below.
"""

d, e, f = 3, 4.5, "Jr"

"""
We can also assign the same value to multiple variables as shown in the code
example below.
"""

x = y = z = "same"

"""
The above code assigns "same" string to the three variables.
"""

# Python Datatypes
"""
Every value in Python is a datatype. Since everythin is an object in Python programming,
datatypes are actually classes and variables are instances (objects) of these classes.
There are varius datatypes in Python and we are going to see some of the important ones
below.
"""

# Python Numbers
"""
Integers, floating point and complex numbers all fall under numbers type in Python.
They are under int, float and complex classes of datatypes. We can use the type()
function to know which class a variable or a value belongs to and isinstance() to check
if an object belongs to a particular class. See examples in code below.
"""

num1 = 5
print(type(num1))
print(type(2.5))
print(isinstance(1+2j, complex))

"""
An integer can be of any length, it is only limited by the memory available. Floating point
can go upto 15 decimal places. Integers and floating points are separated by a decimal point,
1 is an integer while 1.0 is a floating point. A complex number is written in the form
x + yj where x is the real number and y is the imaginary part. Take a look at more examples
below.
"""

num2 = 1234567890123456789
print(num2)
num3 = 0.1234567890123456789
print(num3)
num4 = 1+3j
print(num4)

"""
Notice that the floating point num3 got truncated.
"""

# Python Lists
"""
List is an ordered sequence of items in Python. All items within a list do not have to be of the
same type. Declaring a list is straightforward, all items are comma separated inside of brackets
[]. Below is an example.
"""

lst1 = [1, 2.5, 'Hello']
print(type(lst1))

"""
We can use the slicing operator [] to extract an item or a range of items from a list. Index in
Python starts from 0
"""

lst2 = [4, 10, 15, 20, 25, 30, 35, 40]
print(lst2[2])
print(lst2[0:3])
print(lst2[5:])

"""
Values of a list are mutable meaning you can change the value of any element within a list.
"""

lst3 = [1, 2, 3]
lst3[2] = 4
print(lst3)

# Python Tuple
"""
Tuple is an ordered sequence of items just like a list. The only difference is that a tuple
is immutable. Once a tuple has been created, it cannot be modified. They are used to 
write-protect data and are usually faster than a list as it cannot change dynamically. Tuple
is defined within parenthesis () where items are separated by commas. Check the example
code below.
"""

tpl1 = (5, "Hello", 2.5, 1+4j)
print(type(tpl1))

"""
The slicing operator can be used to access items from a tuple, but we cannot change anything.
"""

print(tpl1[1])
print(tpl1[0:3])

# Python Strings
"""
String is a sequence of unicode characters. We can use single quotes or double quotes to represent
strings. Multi-line strings can be denoted using triple quotes.
"""

str1 = "This is a single line string."
str2 = """This is a
       multi-line string."""
print(type(str1))
print(type(str2))

"""
Just like with lists and tuples, a slicing operator can be used with strings. Strings are immutable.
"""

str3 = "Hello World"
print(str3[1])
print(str3[6:11])

# Python Set
"""
Set is an unordered collection of unique values. It is defined by values separated by commas inside 
of braces {}. Items in a set are not ordered.
"""
set1 = {5, 3, 4, 1, 2}
print(set1)
print(type(set1))

"""
We can perform set operations like union, intersection on two sets. Sets have unique values, they 
eliminate duplicates.
"""

set2 = {1, 2, 2, 3, 3}
print(set2)

"""
Since sets are unordered, indexing has no meaning. Because of that, slicing does not work. If you
try to use it, it will gieve an error; TypeError: 'set' object does not support indexing. 
"""

# Python Dictionary
"""
Dictionary is an unordered collection of key-value pair items. It is generally used when we have a
huge amount of data. They are optimized for retreiving data. We must know the key to retrieve the 
value. In Python, dictionaries are defined within braces {} with each item being a pair of
key:value. Key and value can be of any type.
"""

dct1 = {1: "value", "key": 2}
print(dct1)
print(type(dct1))

"""
We use key to retreive the value and not the other way round.
"""

print(dct1[1])

# Conversation Between Datatypes
"""
We can convert between different datatypes by using the different conversation functions like int(),
float(), str(), etc.
"""

print(float(5))

"""
Conversation from float to int will truncate the decimal (make the value closer to 0)
"""

print(int(10.6))
print(int(-2.3))

"""
Convertion to and from string must contain compatible values.
"""

print(float("2.5"))
print(int(23))

"""
int("lp") with give a ValueError: Invalid literal for int with base 10: 'lp'

We can even convert from sequence to another.
"""

print(set([1, 3, 4]))
print(tuple({3, 5, 6}))

"""
To convert to a dictionary each element must be a pair.
"""

print(dict([[1,2], [2,4]]))
print(dict([(5,6),(7,9)]))