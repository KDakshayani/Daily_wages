employee_name = input("Enter employee name: ")
daily_wage = float(input("Enter daily wage: "))
working_days = int(input("Enter number of working days: "))

total_wages = daily_wage * working_days

print("\n--- Employee Payment Details ---")
print("Employee Name:", employee_name)
print("Daily Wage: Rs.", daily_wage)
print("Working Days:", working_days)
print("Total Wages Payable: Rs.", total_wages)