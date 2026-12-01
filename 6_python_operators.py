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