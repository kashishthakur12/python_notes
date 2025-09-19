#write a program to filter a list of numbers which are divisible by 5
l = [1,2,3,4,5,6,7,8,9,0,12,1,41,44,6,5,686,7]
a = filter(lambda a: a%5==0 ,l)

print(list(a))