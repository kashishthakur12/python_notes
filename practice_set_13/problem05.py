#write a program to find the
# maximum of the number in a
# list using the reduce function.


from functools import reduce
l=[1111,33,44,55,222,66,44,8888,888,4]

def greater(a,b):
    if (a>b):
        return a
    return b
print(reduce(greater,l))