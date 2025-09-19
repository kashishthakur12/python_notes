marks = {
    "harry":100,
    "subham":56,
    "rohan":23,
    0:"harry"#we can write also in integers
}

print(marks.items())
print(marks.keys())
print(marks.values())


marks.update({"harry":99,"renuka":100})
print(marks)

print( marks.get("harry"))#prints none
print (marks["harry"])#return an error

print(marks.pop("harry"))
print(marks)

print(marks.popitem())
print(marks)

marks.setdefault("harry",66)
print(marks)