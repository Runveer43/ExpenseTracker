# Expense Tracker

## Overview

Expense Tracker is a menu-driven Python application developed to help users record, organize, and analyze their daily expenses. The application allows users to add new expenses, view existing records, search expenses by category, and generate a summary of spending across different categories.

The project was built using Object-Oriented Programming (OOP) principles and also incorporates file handling to ensure that expense records are preserved between program executions.

---

## Features

- Add new expense records
- View all saved expenses
- Search expenses by category
- Generate category-wise expense summary
- Save expense data to a file
- Load previously saved expense data automatically
- Handle invalid user inputs using exception handling

---

## OOP Concepts Used

### 1. Abstraction

The project uses an Abstract Base Class named `Record`.

The `Record` class defines the common structure that every financial record should have, such as:

- Amount
- Date
- Display functionality

Since a generic record is incomplete by itself, it is declared as an abstract class and cannot be instantiated directly.

---

### 2. Inheritance

The `Expense` class inherits from the `Record` class.

This allows the `Expense` class to reuse the common attributes and methods defined in `Record` while also introducing expense-specific information such as the category of the expense.

---

### 3. Encapsulation

The expense data is accessed and modified through getter and setter methods rather than being manipulated directly.

This helps maintain control over the data and follows the principle of data hiding.

---

## Project Structure

```text
ExpenseTracker/
│
├── main.py
├── expense.py
├── expense_manager.py
├── expenses.txt
├── README.md
└── screenshots/
```

---

## Class Description

### Record (Abstract Class)

The `Record` class serves as the parent class for all financial records.

#### Attributes

- Amount
- Date

#### Methods

| Method | Purpose |
|----------|----------|
| `get_amount()` | Returns the amount of the record |
| `set_amount()` | Updates the amount |
| `get_date()` | Returns the date |
| `set_date()` | Updates the date |
| `show_record()` | Abstract method that must be implemented by child classes |

---

### Expense Class

The `Expense` class represents a single expense entry.

It inherits common properties from the `Record` class and adds the expense category.

#### Attributes

- Category
- Amount
- Date

#### Methods

| Method | Purpose |
|----------|----------|
| `show_record()` | Displays the expense information |
| `get_category()` | Returns the category |
| `set_category()` | Updates the category |

---

### ExpenseManager Class

The `ExpenseManager` class is responsible for managing all expense records.

It stores expenses, performs searches, generates summaries, and handles file operations.

#### Methods

| Method | Purpose |
|----------|----------|
| `AddExpense()` | Adds a new expense record |
| `ViewExpenses()` | Displays all expenses |
| `SearchExpense()` | Searches expenses using category |
| `categoryList()` | Creates a unique category list |
| `MonthlySummary()` | Generates category-wise and overall spending summary |
| `load_file()` | Loads saved expenses from file |
| `save_record_toFile()` | Saves all expenses to file |

---

## File Handling

The project uses a text file named `expenses.txt` to store expense records.

### Saving Data

Whenever the program exits, all expense records are written to the file.

### Loading Data

When the program starts, previously saved records are automatically loaded from the file.

This ensures that data is not lost between executions.

---

## Exception Handling

Exception handling has been implemented to improve user experience and prevent program crashes.

Examples include:

- Handling invalid numeric input while entering expense amounts
- Preventing unexpected termination due to incorrect user input

---

## How to Run the Project

1. Open the project folder.
2. Run `main.py`.
3. Choose an option from the menu.
4. Add, view, search, or summarize expenses.
5. Exit the program to save records automatically.

---

## Sample Functionalities

- Recording daily expenses
- Tracking spending categories
- Reviewing past expenses
- Calculating total expenditure across categories

---

## Future Improvements

Some features that can be added in future versions include:

- Edit existing expenses
- Delete expenses
- Date validation
- Monthly reports based on calendar months
- Graphical User Interface (GUI)
- Data visualization using charts

---

## Author

**Runveer Rai**

Developed as a Python OOP Mini Project to demonstrate the use of Abstraction, Inheritance, Encapsulation, File Handling, and Exception Handling.