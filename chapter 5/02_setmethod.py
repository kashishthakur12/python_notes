# Duplicates are automatically removed
my_set = {1, 2, 2, 3, 4, 4, 5}
print(my_set)  # Output: {1, 2, 3, 4, 5}

#adding element
my_set.add(6)
print(my_set)  # Output: {1, 2, 3, 4, 5, 6}

#removing element
my_set.remove(3) # Removes 3, raises an error if not found
print(my_set)
my_set.discard(4)  # Removes 4, does NOT raise an error if not found
print(my_set)
popped_element = my_set.pop()  # Removes and returns a random element
print(popped_element)

#set operation
set1 ={1,2,3,4}
set2 = {3,4,5,6}
print(set1 | set2)  
print(set1.union(set2))

#intersection operation
print(set1 & set2)  # Output: {3,4}
print(set1.intersection(set2))  # Same output

#difference operation
print(set1 - set2)  # Output: {1, 2}
print(set1.difference(set2))  # Same output

#symmrtric difference
print(set1 ^ set2)  
print(set1.symmetric_difference(set2))  

#subset,superset,and disjoint checks
A = {1, 2, 3}
B = {1, 2, 3, 4, 5}
C = {6, 7, 8}

print(A.issubset(B))  # True
print(B.issuperset(A))  # True
print(A.isdisjoint(C))  # True

#copying set
T = {1, 2, 3}
K = T.copy()
print(K)  # Output: {1, 2, 3}
