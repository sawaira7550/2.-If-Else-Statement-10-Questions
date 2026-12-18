# Compare a and b without max() or sorting.
# Use if and else to return the greater value.

def find_greater(a, b):
    # Write your code here
    if (a>b):
        return a
    else:
        return b

a=int(input("Enter the number: "))
b=int(input("Enter the number: "))

print(find_greater(a,b))



    
