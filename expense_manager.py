
from expense import Expense

import ast

class ExpenseManager:

    def __init__(self):
        self.expenses = []
    
    def AddExpense(self):
        category = input("Enter your category:")
        e = 1
        while e != 0:
            try:
                amount = float(input("Enter your amount:"))
                e = 0
            except ValueError:
                print("Enter float amounts only!!")
        date = input("Enter date of expense:")

        expense_obj = Expense(category,amount,date)
        x = expense_obj.get_category()
        y = expense_obj.get_amount()
        z = expense_obj.get_date()

        self.expenses.append([x,y,z])

    def ViewExpenses(self):
        for record in self.expenses:
            print(record)
    

    def SearchExpense(self,category_key):
        c = 1
        for record in self.expenses:
            if record[0].lower() == category_key.lower():
                c = 0
                print(record)
        if c == 1:
            print(f"The {category_key} is not found!!")
    

    def categoryList(self):
        self.category_list = []
        self.seen_category = []
        for record in self.expenses:
            if record[0] not in self.seen_category:
                self.category_list.append(record[0])
                self.seen_category.append(record[0])
        return self.category_list

    def MonthlySummary(self,category_list):
        total_cost = 0
        for category in category_list:
            cost = 0
            for record in self.expenses:
                if record[0] == category:
                    cost += record[1]
            total_cost += cost
            print(f"{category} Total: {cost}")
        print(f"Overall Total: {total_cost}")


    def load_file(self):
        with open('expenses.txt','r') as rf:
            for line in rf:
                if line.strip() != '':
                    self.expenses.append(ast.literal_eval(line))


    def save_record_toFile(self):
        with open('expenses.txt','w') as wf:
            for record in self.expenses:
                wf.write(str(record))
                wf.write('\n')





