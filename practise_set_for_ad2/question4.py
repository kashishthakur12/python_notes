#write a program to find the maximum of the numbers in a list using the reduce function.
from functools import reduce
l = [23,346,68,34,335,6]
val = reduce(max,l)
print(val)