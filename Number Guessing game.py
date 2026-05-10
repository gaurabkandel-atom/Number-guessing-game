import random as rd

def get_attempts():
    while True:
        try:
            attempts = int(input("In how many tries do you think you can guess it?"))

            if attempts <= 0:
                print("Attempts should be higher than 0")
            else:
                return attempts
        except ValueError:
            print("Number of tries should be in the form of an integer")
            continue 

def get_numbers():
    while True:
        try:
            Num1 = int(input("Enter the minimum value for the number guessing name: "))
            Num2 = int(input("Enter the maximum value for the number guessing name: "))
        except ValueError:
            print("Please Enter a Integer")
            continue
        if Num1 > Num2:
            print("The minimum value cannot be greater than the maximum value.Try again")
        elif Num1 == Num2:
            print("Both values cannot be equal.Try again")
        else:
            return Num1,Num2
        
def guessing(Num1 , Num2 , attempts, number):
    counter = 1
    while counter <= attempts:
        try:
            Guessed_number = int(input(f"Guess a number between {Num1} and {Num2}:"))
        except ValueError:
            print("Please enter an integer")
            continue
        if Guessed_number < Num1 or Guessed_number > Num2:
            print("Your guess is out of range! Try again")
            continue
        elif Guessed_number == number:
            print(f"You got it right! The number was {number}")
            print(f"In addition you had to guess a total of {counter} time/s to get it correct.")
            break
        elif Guessed_number > number:
            print("Too high! Try again")
        else:
            print("Too low! Try again")
        counter += 1
    else:
        print("Looks like you have ran out of attempts. Better luck next time!")

def get_a_random_number(a , b):
    return rd.randint(a , b)

Num1 , Num2 = get_numbers()

attempts = get_attempts()

number = get_a_random_number(Num1 , Num2)

print(f"Ok, You get a total of {attempts} tries")

guessing(Num1 , Num2 , attempts , number)