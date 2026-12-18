# Check divisibility by 3 and 5 using remainder and and.
# Return a Boolean using if and else.

def check_divisibility_by_both(n):
    # Write your code here
    if(n%3==0 and n%5==0):
        return True
    else:
        return False

n=int(input("Enter the number: "))
print(check_divisibility_by_both(n))
