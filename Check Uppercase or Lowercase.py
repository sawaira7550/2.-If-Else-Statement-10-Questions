# Compare letter with the boundaries A and Z.
# Use if and else to return Uppercase or Lowercase.
def check_letter_case(letter):
    if "A" <= letter <= "Z":
        return "Uppercase"
    else:
        return "Lowercase"

letter=input("Enter the Letter: ")
print(check_letter_case(letter))
