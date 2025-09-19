#using walrus operator

if(n := len([1,2,3,4,5,6,7])) > 5:
    print(f" List is too long ({n} elements,excepted <= 5 )")