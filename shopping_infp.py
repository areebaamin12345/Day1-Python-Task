def show_items(items):
    print("\nYour Shopping List:")
    for item in items:
        print("-", item)


name = input("Enter your name: ")

shopping_list = []

print("Enter 3 items for your shopping list")

for i in range(3):
    item = input("Item " + str(i + 1) + ": ")
    shopping_list.append(item)

budget = int(input("\nEnter your budget: "))

if budget >= 1000:
    message = "You have a good budget."
else:
    message = "Your budget is low."

show_items(shopping_list)

print("\nName:", name)
print(message)