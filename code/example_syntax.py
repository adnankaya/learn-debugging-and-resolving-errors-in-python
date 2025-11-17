# 1. missing colon :
'''following is WRONG usage
if 40 > 10
	print("that is correct")
'''
if 40 > 10: # CORRECT
	print("that is correct")


# 2. Incorrect indentation
'''following is WRONG usage
def hello():
print("hello world")
'''
def hello():
  print("hello world") # CORRECT

# 3. unclosed parantheses, brackets, quotes
'''following is WRONG usage
print("this is learning....."
'''
print("this is learning debugging and resolving errors in python course by adnan kaya") # CORRECT

# 4. using reserved keywords as variable names
'''following is WRONG usage
class = "this is python class"
'''
myclass = "this is python class"

# 5. missing or extra parantheses in function definitions
'''following is WRONG usage
def calculate:
  print("I am calculating...")
'''
def calculate(): # CORRECT
  print("I am calculating...")

class MyClass():
  pass

# 6. assignment (=) inside expression
x = 1453
'''following is WRONG usage
if x=1453:
  print("that is correct")
'''
if x == 1453: # CORRECT usage
  print("that is correct")

# 7. unexpected indent/dedent
print("hey this is proper")
'''following is WRONG usage
    print("what is this usage")
'''


# 8. invalid string quotes or escape
'''following is WRONG usage
print('I'm learning Python')
'''
print("I'm learning Python") # CORRECT
print('is\'nt that working') # CORRECT


# 9. missing comma in lists and dictionaries
fruits = ["watermelon" "apple"] # this concatenates strings
print(fruits)
'''following is WRONG usage
data = {"name":"Adnan" "surname":"Kaya"}
'''
data = {"name":"Adnan","surname":"Kaya"} # CORRECT

# 10. improper import statements
'''following is WRONG usage
import math as
'''
import math as mt # CORRECT
