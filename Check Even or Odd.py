# Check the remainder when n is divided by 2.
# Use if and else to return Even or Odd.

def check_even_odd(n):
    # Write your code here
    if(n%2==0):
      return f"The {n} is Even"
    return f"The {n} is Odd"

n=eval(input("Enter the Number: " ))
print(check_even_odd(n))
