

import datetime


print("welcome to the interactive personal data collector!")

name=input("please enter your name:\n")

age=int(input("please enter your age:\n"))

height=float(input("please enter your height:\n"))

FavouriteNumber = int(input("please enter your FavouriteNumber:\n"))

print("Thank you! Here is the informnation we collected" )


print(f"Name:{name},(type{type(name)},Memory Address:{id(name)})")

print(f"age:{age},(type{type(age)},Memory Address:{id(age)})")

print(f"height:{height},(type{type(height)},Memory Address:{id(height)})")

print(f"FavouriteNumber:{FavouriteNumber},(type{type(FavouriteNumber)},Memory Address:{id(height)})")



currentYear = datetime.datetime.now().year


userAge = currentYear - age


print(f"your birth year is approximately:{userAge},(based on your age of {age})")

print(f"thank you using the Personal Data Collector. GoodBye!")