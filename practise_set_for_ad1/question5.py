num = int(input("enter the number:"))

table = [num*i for i in range(1,11)]
print(str(table))
with open ("tables.txt" ,"a")as f:
    f.write(str(table))
    