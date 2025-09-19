#APPEND
fruits = ["apple", "banana"]
fruits.append("cherry")
print(fruits) 

#INSERT
fruits.insert(1, "mango")
print(fruits)  

#EXTEND
more_fruits = ["cherry", "orange"]
fruits.extend(more_fruits)
print(fruits)

#REMOVE
fruits.remove("banana")
print(fruits)

#POP
popped_item = fruits.pop(1)
print(fruits)  # Output: ['apple', 'cherry']
print(popped_item)


#CLEAR
fruits = ["apple", "banana"]
fruits.clear()
print(fruits)  # Output: []


#INDEX
numbers = [10, 20, 30, 40]
print(numbers.index(30))  # Output: 2


#COUNT
numbers = [1, 2, 3, 1, 1, 4, 2]
print(numbers.count(1))  # Output: 3


#SORT
numbers = [5, 2, 9, 1]
numbers.sort()
print(numbers)  # Output: [1, 2, 5, 9]

numbers.sort(reverse=True)
print(numbers)  # Output: [9, 5, 2, 1]

#REVERSE
fruits = ["apple", "banana", "cherry"]
fruits.reverse()
print(fruits)  # Output: ['cherry', 'banana', 'apple']


#COPY
original = [1, 2, 3]
copy_list = original.copy()
print(copy_list)  # Output: [1, 2, 3]

#LEN
fruits = ["apple", "banana", "cherry"]
print(len(fruits))  # Output: 3
