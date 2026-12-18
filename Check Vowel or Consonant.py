# Check whether letter belongs to the English vowels.
# Use if and else and return Vowel or Consonant.

def check_vowel_consonant(letter):
    # Write your code here
    if (letter=='A' or letter=='E' or letter=='I' or letter=='O' or letter=='U' or letter=='a' or letter=='e' or letter=='i' or letter=='o' or letter=='u'):
        return "Vowel"
    else:
        return "Consonant"

letter=input("Enter Letter: ")
print(check_vowel_consonant(letter))
