from typing import List, Tuple , Dict ,Union
#List of integers
numbers: List[int] = [1,2,3,4,5]

#Tuple of a string and an integer
person: tuple[str,int] = ("Alice ",30)

#Dictionary with string keys and integers value
scores :  Dict[str,int] = {"Alice" :90,"Bob" : 85}

#union type for variabless that can hold multiple types
identifiers : Union[int ,str] = "ID123"
identifier = 12345