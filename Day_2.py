#operators-Operators in general are used to perform operations on values and variables.
#Arithmetic operators are used to perform basic mathematical operations like addition, subtraction, multiplication and division.
#program 1
a = 15
b = 4

print("Addition:", a + b)  

print("Subtraction:", a - b) 

print("Multiplication:", a * b)  

print("Division:", a / b) 

print("Floor Division:", a // b)  

print("Modulus:", a % b) 

print("Exponentiation:", a ** b)  

#Comparison(or Relational) operators compares values. It either returns True or False according to the condition.
#program 2
a = 13
b = 33

print(a > b)
print(a < b)
print(a == b)
print(a != b)
print(a >= b)
print(a <= b)

#Logical operators perform Logical AND, Logical OR and Logical NOT operations. It is used to combine conditional statements.

# The precedence of Logical Operators in Python is as follows:

# Logical not
# logical and
# logical or
a = True
b = False
print(a and b)
print(a or b)
print(not a)

#Bitwise operators act on bits and perform bit-by-bit operations. These are used to operate on binary numbers.

a = 10
b = 4

print(a & b) #and oper
print(a | b) # or oper
print(~a) #not oper
print(a ^ b) #shift oper
print(a >> 2) #right shift
print(a << 2) #left shift

#Assignment operators are used to assign values to the variables. This operator is used to assign the value of the right side of the expression to the left side operand.
a = 10
b = a
print(b)
b += a
print(b)
b -= a
print(b)
b *= a
print(b)
b <<= a
print(b)

# Idenetity oper
#is          True if the operands are identical 
# is not      True if the operands are not identical 
a = 10
b = 20
c = a

print(a is not b)
print(a is c)

# Membership Operators
# "in" and "not in" are the membership operators that are used to test whether a value or variable is in a sequence.
x = 24
y = 20
my_list = [10, 20, 30, 40, 50]

if (x not in my_list):
    print("x is NOT present in given list")
else:
    print("x is present in given list")

if (y in my_list):
    print("y is present in given list")
else:
    print("y is NOT present in given list")



#STRINGS : A string is a sequence of characters inside quotes.
name = "Rakesh"
text = 'Hello World'
print(name)
print(text)
#Multi-line 
text = """This is line 1
This is line 2"""
print(text)
 
#INDEXING 
name = "Rakesh"
print(name[0])   
print(name[3]) 
#NEGATIVE INDEXING
print(name[-1])  
print(name[-2]) 
#String Slicing
text = "DataScience"
print(text[0:4])   # Data
print(text[4:])    # Science
print(text[:4])    # Data
#String Methods
#LOWER/UPPER
text = "Hello"
print(text.lower())
print(text.upper())
#STRIP
text = "  hello  "
print(text.strip())
#REPLACE
text = "I like Java"
print(text.replace("Java", "Python"))
#SPLIT
text = "apple,banana,mango"
print(text.split(","))
#JOIN
words = ["AI", "ML"]
print(" ".join(words))

#string formatting
name = "Rakesh"
age = 22

print(f"My name is {name} and age is {age}")
#format 
print("My name is {} and age is {}".format(name, age))

#STRING CHECKING METHODS
text = "Python123"
print(text.isalpha())  
print(text.isdigit())  
print(text.isalnum())


















