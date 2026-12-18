# Compare marks with the passing mark of 35.
# Return Pass or Fail using if and else.

def check_pass_fail(marks):
    # Write your code here
    if (marks>=35):
        return"Pass"
    else:
        return "Fail"

marks=int(input("Enter the marks: "))
print(check_pass_fail(marks))
