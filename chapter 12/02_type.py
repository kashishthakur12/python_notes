#variable type hint
age : int = 25
n : int = 5

name : str = "harry"

#function type hint
def greeting (name : str) -> str:
    return f"hello, {name}!"

def sum(a: int , b : int) -> int:
    return a+b

#usage
print(greeting("Alice"))#output: hello,alice!