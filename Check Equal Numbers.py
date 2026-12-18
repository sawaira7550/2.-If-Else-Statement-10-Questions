# Compare the values of a and b using equality.
# Use if and else to return Equal or Different.

def check_equal_numbers(a, b):
    # Write your code here
    if (a==b):
        return "Equal"
    else:
        return "Different"

a=int(input("Enter the number: "))
b=int(input("Enter the number: "))

print(check_equal_numbers(a,b))



    
