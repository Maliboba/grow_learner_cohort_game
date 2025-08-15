print("Welcome to the Kitchen Rush!")

# Ask for player name
player_name = input("Enter your name, Chef:\n")

# Ask for starting budget
starting_budget = input("Enter your starting budget (coins):\n")
if starting_budget.isdigit():
    budget = int(starting_budget)
else:
    budget = 100  
    print("Invalid input. Starting budget set to 100 coins.")

print(f"Hello Chef {player_name}! You have {budget} coins to start.\n")

#Choices
print("Choose your cooking method:")
print("A: Baking (100 coins)")
print("B: Frying (130 coins)")
print("C: Grilling (200 coins)")
print("D: Boiling (150 coins)")
choice = input("Enter A, B, C, or D:\n").upper()

if choice == "A" and budget >= 100:
    cooking_method = "Baking"
    budget -= 100
elif choice == "B" and budget >= 130:
    cooking_method = "Frying"
    budget -= 130
elif choice == "C" and budget >= 200:
    cooking_method = "Grilling"
    budget -= 200
elif choice == "D" and budget >= 150:
    cooking_method = "Boiling"
    budget -= 150
else:
    cooking_method = "No Cooking method"
    print("Not enough coins, you start without a cooking method.")

print(f"You chose: {cooking_method}")
print(f"Coins left: {budget}\n")

# Buy ingredients 2
ingredients = {"Yam": 20, "Eggs": 15, "Meat": 50, "cake": 30}
market = []

print("Available ingredients:")
for item in ingredients:
    print(f"{item} - {ingredients[item]} coins")

for i in range(2):
    ingredient = input(f"Choose ingredient {i+1} to buy:\n").title()
    if ingredient in ingredients:
        price = ingredients[ingredient]
        if budget >= price:
            budget -= price
            market.append(ingredient)
            print(f"Bought {ingredient}. Coins left: {budget}")
        else:
            print("Not enough coins to buy that ingredient.")
    else:
        print("Ingredient not available.")

print(f"Your ingredients: {market}\n")

# for C Cook and earn coins based on cooking method and ingredients
if cooking_method == "Grilling" and "Meat" in market:
    print("😽Great grilled meat! You earn 100 coins.")
    budget += 100
elif cooking_method == "Baking" and "Flour" in market:
    print("😘Delicious baked goods! You earn 70 coins.")
    budget += 70
elif cooking_method == "Frying" and ("Eggs" in market or "Meat" in market):
    print("💕Tasty fried dish! You earn 80 coins.")
    budget += 80
else:
    print("❤️Super Yummys dish. You earn 30 coins.")
    budget += 30

print(f"Coins after cooking: {budget}\n")

