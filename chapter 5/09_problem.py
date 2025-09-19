#can you chnage the values inside a list which is contained in set S?
s={8,6,12,"kashish",[1,2]}

#firstly we are not including a list inside a set
#and in set we cannot doing indexing
'''No, you cannot change the values inside the list [1,2] in the set S.

Why?
A set in Python only contains immutable (unchangeable) elements because sets use hashing for fast lookups.
Lists are mutable, meaning they can be changed (e.g., adding or modifying elements), so they cannot be added to a set.'''