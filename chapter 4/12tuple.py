#perations of tuple

#indexing
t = (10, 20, 30, 40)
print(t[0])   # Output: 10
print(t[-1])  # Output: 40 (last element)

#slicing
t0 = (10, 20, 30, 40, 50)
print(t0[1:4])   # Output: (20, 30, 40)
print(t0[:3])    # Output: (10, 20, 30)
print(t0[-3:])   # Output: (30, 40, 50)

#concation
t1 = (1, 2, 3)
t2 = (4, 5, 6)
result = t1 + t2
print(result)  # Output: (1, 2, 3, 4, 5, 6)

#repetition
t3 = (1, 2, 3)
print(t3 * 3)  # Output: (1, 2, 3, 1, 2, 3, 1, 2, 3)

#memebership test
t4 = (10, 20, 30, 40)
print(20 in t4)   # Output: True
print(50 not in t4)  # Output: True

#length of a tuple
t5 = (10, 20, 30, 40)
print(len(t5))  # Output: 4
