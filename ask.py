#simple code to generate your aim age year
import datetime
name = input("What's your name? ")

age = int(input("Enter your age: ")
          
          )
aim_age = int(input("What age u wanna be? "))
abh_samay = datetime.date.today()
year = abh_samay.year

delta = aim_age - age

_answer_ = year + delta
print(f"You will be {aim_age}, by {_answer_}")


