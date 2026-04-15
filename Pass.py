import random
import string

def generate_pass(l, letter, num, symbols):
    characters = ""

    if letter:
        characters += string.ascii_letters
    if num:
            characters += string.digits
    if symbols:
            characters += string.punctuation

    if characters == "":
            return "select one option."
        
    passw = "".join(random.choice(characters) for _ in range(l))
    return passw

def main():
    print("==== RANDOM PASSWORD GENERATOR ====")

    try:
        l = int(input("Enter the password length: "))
        letter = input("Include letters? (yes/no): ").lower() == 'yes'
        num = input("Inlude numbers? (yes/no): ").lower() == 'yes'
        symbols = input("Include symbols? (yes/no): ").lower() == 'yes'

        passw = generate_pass(l,letter,num,symbols)

        print("Generated Password:", passw)

    except:
        print("Invalid Input!")

main()

