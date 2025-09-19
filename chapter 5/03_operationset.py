
#UPDATE A SET
I = {1, 2, 3}
I.update([4, 5, 6])  
print(I)  # Output: {1, 2, 3, 4, 5, 6}


Q = {1, 2, 3, 4}
P = {3, 4, 5, 6}

Q.intersection_update(P)
print(Q)  # Output: {3, 4} (Only common elements remain)

Q = {1, 2, 3, 4}
Q.difference_update(P)
print(Q)  # Output: {1, 2} (Removes elements found in B)

Q = {1, 2, 3, 4}
Q.symmetric_difference_update(P)
print(Q)  # Output: {1, 2, 5, 6} (Keeps elements in either set, but not both)
