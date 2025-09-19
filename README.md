# Expense Tracker CLI  

A simple **Command Line Interface (CLI)** application to track your daily expenses and generate insightful reports using **Python** and **Pandas**.  
The app stores data in a JSON file and allows you to add new expenses or print analysis reports (monthly or weekly).  

---

## ✨ Features
- Track daily expenses stored in `expenses.json`.
- Automatically fills missing days with *No spending*.
- Display expenses for a specific month.
- Display expenses for the last week.
- Identify the most frequent expense during the month or week.
- Calculate the total amount spent for each month.

---

## 📂 Project Structure
.
├── expenses_tracker.py     # Main CLI application
├── expenses_analysis.py    # Analysis and reporting functions
└── expenses.json           # Data file (auto-generated)

---

## ⚙️ Requirements
- Python 3.8+
- Libraries:
  - pandas

### Install dependencies:
1. Manually:
   ```bash
   pip install pandas
   ```
1. By requirements file:
   ```bash
   pip install -r requirements.txt
   ```

---

## 🚀 Usage
1. Add a new expense
   ```bash
   python expenses_tracker.py add "coffee" 20
    ```
  >➡️ Adds a new expense for today with the description coffee and amount 20.

2. Print expenses for a specific month
   ```bash
   python expenses_tracker.py print m 9
   ```
  >➡️ Displays all daily expenses for September (month 9), including the most frequent expense and the total amount per month.
3. Print expenses for the last week
   ```bash
   python expenses_tracker.py print w
    ```
  >➡️ Shows all daily expenses for the last week, including the most frequent expense.

---

## 📊 Example Output
command:
```bash
python expenses_tracker.py print m 9
```
output:
```sql
This your expenses in evry day in the month 9Th.
date        day_amount
2025-09-01  10
2025-09-02  0
2025-09-03  15
======================
The thing you spent the most on during the month is... [coffee]
======================
The totall amount you spent in evry month...
month   amount_
9       25
======================
```

---

## 📝 Notes

- If expenses.json does not exist, it will be created automatically.

- If the file is corrupted or invalid, it will be reset as an empty list.

- Invalid commands will display an error message with usage examples.

---

## 🔮 Future Improvements

- Support exporting data to other formats (CSV/Excel).

- Add graphical visualizations (using Matplotlib or Seaborn).

- Add search functionality by description.


