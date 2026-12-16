def display_bar_chart(summary):  
    categories = list(summary.keys())  
    amounts = list(summary.values())  
    plt.figure(figsize=(10, 6))  
    plt.bar(categories, amounts, color='skyblue')  
    plt.title('Monthly Expense Summary by Category')  
    plt.xlabel('Category')  
    plt.ylabel('Amount')  
    plt.xticks(rotation=45)  
    plt.tight_layout()  
    plt.show()  
  
def display_pie_chart(summary):  
    categories = list(summary.keys())  
    amounts = list(summary.values())  
    plt.figure(figsize=(8, 8))  
    plt.pie(amounts, labels=categories, autopct='%1.1f%%', startangle=140)  
    plt.title('Expense Distribution by Category')  
    plt.show()  
  
def main():  
    print("Expense Tracker")  
8 
 
    while True:  
        print("\nOptions:")  
        print("1. Add an Expense")  
        print("2. View Summary")  
        print("3. Exit")  
        choice = input("Enter your choice: ")  
        if choice == "1":  
            date = input("Enter the date (YYYY-MM-DD): ")  
            while True:  
                try:  
                    amount = float(input("Enter the amount: "))  
                    break  
                except ValueError:  
                    print("Invalid amount. Please enter a number.")  
            category = input("Enter the category (e.g., Food, Utilities, Transport,  
Medical): ")  
            add_expense(date, amount, category)  
            print("Expense added successfully!")  
        elif choice == "2":  
            if expenses:  
                summary = generate_summary()  
                print("\nMonthly Summary:")  
                for category, amount in summary.items():  
                    print(f"{category}: {amount:.2f}")  
                display_bar_chart(summary)  
                display_pie_chart(summary)  
9 
 
            else:  
                print("No expenses recorded.")  
        elif choice == "3":  
            print("Thank you")  
            break  
        else:  
            print("Invalid choice. Please try again.")  
  
if __name__ == "__main__":  
    main()