
employee_name = input("Enter employee name: ")
daily_wage = float(input("Enter daily wage: "))
working_days = int(input("Enter number of working days: "))

total_wages = daily_wage * working_days
final_amount = total_wages + 200

print("\n--- Employee Payment Details ---")
print("Employee Name:", employee_name)
print("Daily Wage: Rs.", daily_wage)
print("Working Days:", working_days)
print("Total Wages: Rs.", total_wages)
print("Additional Amount: Rs. 200")
print("Final Wages Payable: Rs.", final_amount)
