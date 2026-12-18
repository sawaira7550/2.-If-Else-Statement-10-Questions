# Compare a and b without min() or sorting.
# Use if and else to return the smaller value.

def find_smaller(a, b):
    # Write your code here
    if (a<b):
        return a
    else:
        return b

a=int(input("Enter the number: "))
b=int(input("Enter the number: "))

print(find_smaller(a,b))



    
