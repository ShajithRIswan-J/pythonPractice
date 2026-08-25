char=input("Enter a character: ")
if char in 'aeiouAEIOU':
    print(char,"is a Vowel")    
elif char.isalpha():
    print(char,"is a Consonant")
else:
    print("Invalid Input")
