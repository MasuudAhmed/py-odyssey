"""Identity operators are used to compare the objects, not if they are equal, but if they are actually the same object, with the same memory location:
"""
x = ["Monday","Tuesday","Wednesday"]
y = ["Monday","Tuesday","Wednesday"]
z = y
#is
print(y is z)
#Answer is true because they are sharing the same memory location.
print(x is y)
#Answer is false because x is not the same object as y/they are not sharing the same memory location
print(x == y)
#equals to counts the number of itms in a list
#is not
print(x is not y)
print(z is not y)
print(x != z)