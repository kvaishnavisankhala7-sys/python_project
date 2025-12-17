# SIMPLE PAYROLL SYSTEM

import pandas as pd
import matplotlib.pyplot as plt
from datetime import date

# ---------- DECORATOR ----------
def show_status(func):
    def wrapper(*args, **kwargs):
        print("\nPayroll started...")
        result = func(*args, **kwargs)
        print("Payroll finished.\n")
        return result
    return wrapper


# ---------- EMPLOYEE CLASS ----------
class Employee:
    def __init__(self, emp_id, name, role, salary):
        self.emp_id = emp_id
        self.name = name
        self.role = role
        self.salary = salary


# Salary Rules
class SalaryRules:
    tax = lambda sal: 0.10 if sal <= 50000 else 0.20
    pf = 0.05
    insurance = 1500


# PaySlip Class
class PaySlip:
    def create(self, emp, data):
        file_name = f"payslip_{emp.emp_id}.txt"
        with open(file_name, "w") as f:
            f.write("----- PAYSLIP -----\n")
            f.write(f"ID: {emp.emp_id}\n")
            f.write(f"Name: {emp.name}\n")
            f.write(f"Role: {emp.role}\n")
            f.write(f"Date: {date.today()}\n\n")

            for key, value in data.items():
                f.write(f"{key}: ₹{value}\n")

        print(f"Payslip saved as {file_name}")


# ---------- PAYROLL PROCESS ----------
class Payroll:

    @show_status
    def calculate(self, emp):
        base = emp.salary

        # Bonus
        if emp.role.lower() == "developer":
            bonus = base * 0.10
        else:
            bonus = base * 0.05

        # Deductions
        tax_amt = base * SalaryRules.tax(base)
        pf_amt = base * SalaryRules.pf
        insurance = SalaryRules.insurance

        net = base + bonus - (tax_amt + pf_amt + insurance)

        return {
            "Base Salary": base,
            "Bonus": bonus,
            "Tax": tax_amt,
            "PF": pf_amt,
            "Insurance": insurance,
            "Net Salary": net
        }


# ---------- MAIN PROGRAM ----------
employees = []
num = int(input("Enter number of employees: "))

for i in range(num):
    print(f"\nEnter details for employee {i+1}")
    emp_id = input("Employee ID: ")
    name = input("Name: ")
    role = input("Designation: ")
    salary = float(input("Base Salary: "))

    employees.append(Employee(emp_id, name, role, salary))

payroll = Payroll()
slip = PaySlip()
records = []

for emp in employees:
    salary_data = payroll.calculate(emp)
    slip.create(emp, salary_data)

    records.append({
        "ID": emp.emp_id,
        "Name": emp.name,
        "Base": salary_data["Base Salary"],
        "Bonus": salary_data["Bonus"],
        "Tax": salary_data["Tax"],
        "Net Salary": salary_data["Net Salary"]
    })

# ---------- CSV ----------
df = pd.DataFrame(records)
df.to_csv("payroll.csv", index=False)
print("\npayroll.csv generated")

# ---------- CHART ----------
summary = df[["Base", "Bonus", "Tax"]].sum()
plt.pie(summary, labels=summary.index, autopct="%1.1f%%")
plt.title("Salary Distribution")
plt.show()