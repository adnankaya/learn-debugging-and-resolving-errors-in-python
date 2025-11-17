# infinite loops
# count = 0
# while count < 5:
#     print("processing ...", count)
#     # do some more opreations..
#     # do some more opreations..
#     # do some more opreations..
#     # do not forget incrementing count
#     count = count + 1


# # 2. missing return statement
# def find_discount(price):
#     if price > 50:
#         return price * 0.9 # do not forget return because you want discounted value
#     return price

# result = find_discount(100)
# print(result)


# # 3. flow control and scope errors
# def get_ticket(age):
#     if age < 12:
#         return 5
#     elif age < 18:
#         return 10
#     return 20

# print(get_ticket(8))
# fix

# # 4. shadowing variables accidentally
# total = 100 # global variable

# def apply_tax(total): # this total parameter is local variable/parameter
#     total = total * 1.2
#     return total
# apply_tax(50)
# print("total:",total)
# # fix
# def apply_tax(amount):
#     return amount * 1.2

# total = 100
# new_total = apply_tax(total)
# print("new total",new_total)

# # 5 modifying list while iterating over it
# data = [1,2,3,4]
# for num in data:
#     if num == 2:
#         data.remove(num)
#     print(data)

# #

# 8. `==` and `is` confusing
# a = [1,2,3]
# b = [1,2,3]
# print(a == b) # compare by values
# print(a is b) # compare by reference/memory location

# 7. incorrect assumptions about mutability
names = ["Muhammed", "Ahmed"]

backup = names

backup.append("Salahaddin")

print("original names",names)
print("backup names",backup)
# problem copying reference into backup
