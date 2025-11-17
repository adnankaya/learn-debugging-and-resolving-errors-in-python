# 1. NameError: name is not defined

hello = "this is hello message"
print(hello)

# 2. TypeError 

result = str(1453) + "Istanbul"
print(result)

# 3. IndexError
mylist = [10, 20, 30]
print(mylist[2])

# 4. KeyError
data = {"name": "Adnan", "surname": "Kaya"}
print(data["name"])
print(data.get("age", 30))

# 5. ZeroDivisonError
x = 100
y = 0
if y == 0:
    pass # do something here
else:
    print(x/y)

# 6. FileNotFoundError , os
# with open("myexample.json", "r") as f:
#     print(f.read())

# 7. AttributeError
mystr = "hello"
# mystr.append(" world")
mystr = f"{mystr} world"

# 8. ImportError / ModuleNotFoundError
# import mymodlue

# 9. ValueError
# number = int("adnan")
# print(number)

# 10. RecursionError
def infinite_func():
    # we may use counter here
    infinite_func()

infinite_func()
