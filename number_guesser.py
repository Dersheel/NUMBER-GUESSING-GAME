import random
top_of_range = input("enter a number: ")
if top_of_range.isdigit():
    top_of_range = int(top_of_range)
    if (top_of_range <= 0):
        print("Enter a larger no.")
        quit()
else:
    print("Please enter a digit!")
    quit() 

random_number = random.randint(1,top_of_range)
guess_count = 0
while True:
    user_guess = input("Enter your guess: ")
    if user_guess.isdigit():
        user_guess = int(user_guess)
        guess_count+=1
    else:
        print("Please enter a digit!")
        continue
    if user_guess == random_number:
        print("You have guessed it right!")
        break
    elif (user_guess > random_number):
        print("The no. is smaller than your guessed no.")
    else:
        print("The no. is greater than your guessed no.")

print(f"You have guessed the no. in {guess_count} guesses")
