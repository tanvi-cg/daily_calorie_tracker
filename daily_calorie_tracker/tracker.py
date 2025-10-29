#Tanvi Choudhary,6 October,2025, Daily Clorie Treacker
print("Welcome to my program.")
print("The'#' symbol is used to add comment lines to the program that has no certain role in the code and is not executed.")
meal=[]
calorie=[]
amount=int(input("How many meals do you want to enter?:"))
for i in range(amount):
    name=input("Enter the meal name:")
    cals=int(input("Enter the number of calories consumed in the meal:"))

    meal.append(name)
    calorie.append(cals)

print(f"Meals consumed today:{meal}.")
print(f"Number of calorie consumed today:{calorie}.")
total_calorie=sum(calorie)
print(f"The total calorie intake is:{total_calorie}")

average = total_calorie / len(calorie)
print(f"The average calorie to be consumed is :{average}")

calorie_limit=int("2400")
print(f"The calorie limit is:{calorie_limit}")

if total_calorie > calorie_limit:
    print("Caution!:You've exceeded the daily calorie limit.")

elif calorie_limit > total_calorie:
    print("Perfectly fine!!:You are under the daily limit.")

else:
    print("ATE TOO MUCH FOR THE DAY,EITHER WAYS HAVE FUN!") 


print("\nMeal.     nameClorie")
print("-"*40)
print(f"{'total_calorie:':<15}{total_calorie:>10.0f}")
print(f"{'average:':<15}{average:>10.2f}")






