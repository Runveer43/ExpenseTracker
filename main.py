from expense_manager import ExpenseManager

e_obj = ExpenseManager()
e_obj.load_file()

c = 1
while c != 0:
    print('''
             1. Add Expense
             2. View Expenses
             3. Search Expense
             4. Monthly Summary
             5. Exit ''')
    d = 1
    while d != 0:
        try: 
            choice = int(input("Enter your choice:"))
            d = 0
        except ValueError:
            print("Enter integer based choices only!!")
    
    match choice:
        case 1:
            e_obj.AddExpense()
        case 2:
            e_obj.ViewExpenses()
        case 3:
            category_key = input("Enter the category to search:")
            e_obj.SearchExpense(category_key)
        case 4:
            category_list = e_obj.categoryList()
            e_obj.MonthlySummary(category_list)
        case 5:
            print("The EXPENSE TRACKER has been terminated successfully!!")
            c = 0 
        case _:
            print("INVALID CHOICE!! PLEASE ENTER AGAIN!!")


e_obj.save_record_toFile()

            






