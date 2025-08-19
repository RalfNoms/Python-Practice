
hours = int(input("Enter hours worked: "))
hourly = int(input("Enter hourly rate: "))

def employee(hours, hourly):
    if hours > 40:
        regular_pay = 40 * hourly  
        overtime_hours = hours - 40  
        overtime_pay = overtime_hours * hourly * 1.5 
    else:
        regular_pay = hours * hourly  
        overtime_pay = 0  

    return regular_pay, overtime_pay


if hours < 0 or hourly < 0:
    print("Invalid input. Hours and rate must be positive.")
else:
    regular, overtime = employee(hours, hourly)
    total = regular + overtime  
    print("Regular Pay:", regular)
    print("Overtime Pay:", overtime)
    print("Total Salary:", total)


  
  

