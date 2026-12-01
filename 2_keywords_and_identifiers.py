# Keywords
"""
Keywords are the reserved words in Python. We cannot use them as variable names,
function names or any other identifier. They have already been preserved to be
used for syntac and structure purposes.
Keywords in Python sensitive and must be written as required.
All the keywords except True, False and None are written in lowercase and must
be written as it is.

Below are some of the mostly used Keywords in Python:

False, class, finally, is, return,
None, continue, for, lambda, try,
True, def, from, nonlocal, while,
and, del, global, not, with,
as, elif, if, or, yield,
assert, else, import, pass,
break, except, in, raise
"""

# Identifiers
"""
An identifier is the name given to an entity like class, function, variable name etc.
It helps differentiate one entity from another.

There are rules for writing identifiers in Python.
1. You can write an identifier with a combination of lowercase letters (a-z), uppercase
letter (A-Z) or digits (0-9) or an underscore (_). Names like myClass, var_1, and
print_this_to_screen are all valid examples.
2. An identifier cannot start with a digit so 1variable is invalid but variable1 is valid.
3. Keywords cannot be used as identifiers. It wil throw a "Syntax Error: Invalid Syntax".
4. Special symbols like !, @, #, $, % etc cannot be used in identifiers.
It will also throw a "Syntax Error: Invalid Syntax".
5. Identifier can be of any length.

# Things to Care About
Python is a case sensitive language so variable and Variable are not the same. Write names
that makes sense, for example while c = 10 is valid, writing count = 10 is better and
gives you the ability to know what it is when you look at your code later on. Multiple words
separated by an underscore can also be used as identifiers for example, this_is_a_variable.
You can also use came-case style of writing, that is, capitalize the first letter of every
word in the name except for the first word without having any spaces between them, for
example firstVariableName.
"""