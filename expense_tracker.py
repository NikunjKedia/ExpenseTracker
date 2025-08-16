expenses = []
def add_expenses(): 
    exp = input("Enter the name of the expense: ")
    amt = int(input("Enter the amount in INR: "))
    category = input("Enter the type/category of the expense: ")
    date = input("Enter the date of the expense(DD-MM-YY): ")
    info = {
        "Name" : exp,
        "Amount" : amt,
        "Category" : category,
        "Date" : date
         }
    expenses.append(info)
    print(f"Expense added: {exp}, ₹{amt} on {date}.")

def view_expenses():
    if len(expenses) == 0:
        print("No expenses to display.")
        return
    
    print("Your Expense(s):- \n")
    for i, exp in enumerate(expenses, 1):
        print(f"Expense #{i}:")
        for key, values in (exp.items()):
            print(f"{key}: {values}")
        print("-" * 20) #Seperator

# while True:
#     user_inp = input("Do you want to add your expense(s) (y/n): ")
#     if user_inp.lower() == "y":
#         add_expenses()
#     elif user_inp.lower() == "n":
#         view_inp = input("Do you want to view expense(s) (y/n): ")
#         if view_inp.lower() == "y":
#             view_expenses()
#         elif view_inp.lower() == "n":
#             print("This program is now exiting.")
#             break
#     else:
#         print("Please try again.")

def main_menu():
    while True:
        print("\n---Expense Tracker---")
        print("1. Add expense(s);")
        print("2. View expense(s);")
        print("3. Exit.")

        choice = int(input("Enter your choice (1/2/3): "))
        if choice == 1:
            add_expenses()
        elif choice == 2:
            view_expenses()
        elif choice == 3:
            print("Exiting now...")
            break
        else:
            print("Invalid choice. Please try again.")
main_menu()