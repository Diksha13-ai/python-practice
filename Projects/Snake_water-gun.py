computer = -1   # Example: computer chose 'w' (wolf)
user = input("Enter your choice (w for wolf, s for snake, g for gun): ")

# Mapping
dict_map = { 'w': -1, 's': 1, 'g': 0 }

# Convert user input into numeric choice
choice = dict_map[user]

if computer == choice:
    print("Draw")
else:
    if computer == -1 and choice == 1:
        print("User wins")
    elif computer == -1 and choice == 0:
        print("User loses")
    elif computer == 1 and choice == -1:
        print("User loses")
    elif computer == 1 and choice == 0:
        print("User wins")
    elif computer == 0 and choice == 1:
        print("User loses")
    elif computer == 0 and choice == -1:
        print("User wins")
    else:
        print("Something went wrong")

