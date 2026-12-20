#ExpenseTracker :
import csv

def save_expenses():
    with open("expenses.csv", "w", newline = "") as file:
        writer = csv.DictWriter(file, fieldnames = ["item", "amount", "category"])
        writer.writeheader()
        writer.writerows(expenses)
        
def load_expenses():
    try:
        with open("expenses.csv", "r") as file:
            reader = csv.DictReader(file)
            result = []
            for row in reader:
                row["amount"] = float(row["amount"])
                result.append(row)
            return result
    except FileNotFoundError:
        return []
    
expenses = load_expenses()

while True:
    print("\n1. Add expense")
    print("2. View expenses")
    print("3. Show total")
    print("4. Quit")
    
    choice = input("Choice: ")
    
    if choice == "1":
        item = input("Item: ")
        category = input("Category: ")
        
        try:
            amount = float(input("Amount: "))
        except ValueError:
            print("Numbers only!")
            continue
        
        expense = {"item": item, "amount": amount, "category": category}
        expenses.append(expense)
        save_expenses()
        print("Expense added!")
    elif choice == "2":
        number = 1
        if len(expenses) == 0:       
            print("No expenses yet!")  
        else:         
            for expense in expenses:
                print(f"{number}. {expense['item']} - {expense['amount']} - {expense['category']}")    
                number += 1  
    elif choice == "3":
        total = 0.0
        for expense in expenses:
            total += (expense["amount"])
        print(f"Total: {total} $")
    elif choice == "4":
        break
    else:
        print("Invalid Choice!")      