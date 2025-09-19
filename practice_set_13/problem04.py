# write a program to filter a list of numbers which are divisible by 5.
def divisible5(n):
    if(n%5 == 0):
        return True
    return False

a = [1,2,345435,567,8658,53,5353,53454,55555,555,55,5]

f = list(filter(divisible5,a))
print(f)