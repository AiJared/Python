# Python Operators
"""
Operators are special symbols in Python that carry out arithmetic and logical
computations. The value that the operator operates on is called the operand.
For example.
"""

print(2 + 3)

"""
Here + is the operator, 2 and 3 are the operands and 5 is the output of that
operation.
"""

# Types of Operators in Python
"""
1. Arithmetic Operators.
2. Comparison (Relational) Operators.
3. Logical (Boolean) Operators.
4. Bitwise Operators.
5. Assignment Operators.
6. Special Operators.
"""

# Arithmetic Operators
"""
Arithmetic operators handle mathematical calculations like addition, subtraction, division
multiplication and the operators for these are the usual obvious ones. There are other 
mathematical calculations that are also dealt with here and the operators are a bit
different and specific.
Modulus for example is the remainder of a division operations and it's operator is %.
Floor division is the division that results into whole number adjusted to the left in the number line
and the operator is //.
Exponent is left operand raised to the power of the right and it's operator is **.
Checkout the examples in the code below.
"""

num1 = 15
num2  = 4

print(num1 + num2)
print(num1 - num2)
print(num1 * num2)
print(num1 / num2)
print(num1 % num2)
print(num1 // num2)
print(num1 ** num2)

# Comparison Operators
"""
Comparison operators are used to compare between values. It either returns True or False
depending on the condition. So we have:
> True if the left operand is greater than the right operand.
< True if the left operand is smaller than the right operand.
== True if the left operand is equal to the right operand.
!= True if the left operand is not equal to the right operand.
>= True if the left operand is greater than or equal to the right operand.
<= True if the left operand is smaller than or equal to the right operand.
The code below shows some examples.
"""

num3 = 10
num4 = 12
print("num3 > num4", num3 > num4)
print("num3 < num4", num3 < num4)
print("num 3 equals num4", num3 == num4)
print("num3 != num4", num3 != num4)
print("num3 >= num4", num3 >= num4)
print("num3 <= num4", num3 <= num4)

# Logical Operators
"""
Logical operators are the and, or and not.
and - True if both operands are true.
or - True if either of the operands is true.
not - True if operand is False (complements operand).
The code below shows some exmamples to work with.
"""

op1 = True
op2 = False
print("op1 and op2 is ", op1 and op2)
print("op1 or op2 is ", op1 or op2)
print("not op1 is", not op1)

# Bitwise Operators
"""
Bitwise operators act on operands as if they were a string of binary digits. They
work bit by bit which technically is where the name come from. For example 2 is 10
in binary and 7 is 111.
Let bt1 = 10 (0000 1010 in binary) and bt2 = 4 (0000 0100 in binary), here is how we would
use them:
& is Bitwise AND, bt1 & bt2 = 0 (0000 0000)
| is Bitwiae OR, bt1 | bt2 = 14 (0000 1110)
~ is Bitwise NOT, ~bt1 = -11 (1111 0101)
^ is Bitwise XOR, bt1^bt2 = 14 (0000 1110)
>> is Bitwise right shift, bt1>>2 = 2 (0000 0010)
<< is Bitwise left shift, bt1<<2 = 42 (0010 1000)
"""

# Assignment Operators
"""
Assignment operators are used in Python to assign values to variables. If we were to say
x = 10, = is an assignment operator that assings the value 10 in the right to the variable
x in the left. There are more other compound assignment operators such as x += 5 that adds
the value in the right to the variable and later assigns the same, it is the same as 
x = x + 5. Below are more assignment operators as we use them in Python:
=, x = 5, equivalent to x = 5.
+=, x += 5, equivalent to x = x + 5.
-=, x -= 5, equivalent to x = x - 5.
*=, x *= 5, equivalent to x = x * 5.
/=, x /= 5, equivalent to x = x / 5.
%=, x %= 5, equivalrnt to x = x % 5.
//=, x //= 5, equivalent to x = x // 5.
**=, x ** 5, equivalent to x = x ** 5.
&=, x &= 5, equivalent to x = x & 5.
|=, x |= 5, equivalent to x = x | 5.
^=, x ^= 5, equivalent to x = x ^ 5.
>>=, x >>= 5, equivalent to x = x >> 5.
<<=, x <<=5, equivalent to x = x << 5. 
"""

# Special Operators
"""
There are a few more special types of operators offered by Python like identity operator and
membership operator as shown below with examples.
"""

# Identity Operators
"""
is and is not are Python's identity operators, they are used to check if two values (or variables)
are located in the same part of the memory. You should note that two variables that are
equal does not imply that they are identical.
is, True if the operands are identical (i.e. refer to the same object), for example x is True.
is not, True if the operands are not identical (i.e. the do not refer to the same object), for
example x is not True. Checkout the example below.
"""

x1 = 5
y1 = 5
x2 = "Hello"
y2 = "Hello"
x3 = [1,2,3]
y3 = [1,2,3]
print(x1 is not y1)
print(x2 is y2)
print(x3 is y3)

"""
Now we can see that x1 and y1 are integers of the same value hence equal and identical. The
same is true for x2 and y2 since they are strings of the same value and identical. However,
x3 and y3 are not identical even though they are lists of the same values. The reason is that
since lists are mutable, the interpreter puts each in it's own memory location.
"""

# Membership Operators
"""
in and not in are membership operators. They are used to test if values are in a given sequence of
values (string, list, tuple, set and dictionary). In a dictionary, they only check if key is member
and not the value. Check out the example below.
"""

st = "Hello world"
dct = {1: "Hello", 2: "world"}

print("H" in st)
print("Hello" not in st)
print(1 in dct)
print("a" in dct)