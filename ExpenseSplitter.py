import csv
from tabulate import tabulate

def add_expense(expenses, people):
    payer = input("Who paid? ").strip()
    if payer not in people:
        print("❌ Payer not in the group!")
        return
    
    try:
        amount = float(input("Amount paid: "))
    except ValueError:
        print("❌ Invalid amount")
        return


    involved = input("Who are involved (comma separated names, leave empty for all)? ").strip()
    if involved:
        involved_list = [p.strip() for p in involved.split(',') if p.strip() in people]
    else:
        involved_list = people[ : ] #everyone

    if not involved_list:
        print("❌ No valid people selected")
        return
    
    #Save expense
    expenses.append({
        "payer" : payer,
        "amount" : amount,
        "involved" : involved_list
    })
    print("✅ Expense added successfully!")

def calculate_balances(expenses, people):
    balances = {p: 0 for p in people}

    for exp in expenses:
        payer = exp["payer"]
        amount = exp["amount"]
        involved = exp["involved"]

        split_amount = amount / len(involved)

        #payer gave money -> add
        balances[payer] += amount

        # Each involved owes their share
        for person in involved:
            balances[person] -= split_amount

    return balances


def show_balances(balances):
    print("\n📊 Final Balances:")
    table = [(person, f"{balance:.2f}") for person, balance in balances.items()]
    print(tabulate(table, headers=["Person", "Blanace"], tablefmt= "fancy_grid"))

def main():
    print("=== 💰 Smart Expense Splitter ===")
    people = [p.strip() for p in input("Enter names (comma seperated): ").split(',')]

    expenses = []
    while True:
        print("\nOptions:")
        print("1. Add expense")
        print("2. Show balances")
        print("3. Exit")
        choice = input("Choose: ")

        if choice == "1":
            add_expense(expenses, people)
        elif choice == "2":
            balances = calculate_balances(expenses, people)
            show_balances(balances)
        elif choice == "3":
            print("👋 Goodbye!")
            break
        else:
            print("❌ Invalid choice, try again.")

if __name__ == "__main__":
    main()