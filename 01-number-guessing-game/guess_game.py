import random

print("Welcome to number guessing game")
print("I have selected the number between 1 and 100")
print("Try to select it!")

number= random.randint(1,100)

tries=0;

while True:
    guess=int(input("Enter the number u would like to guess"))

    tries +=1
    if guess<number:
        print("To low Try again")
    elif guess>number:
        print("To high Try again")    
    else:
        print(f"Correct you gussed in {tries} attempts")
        break    