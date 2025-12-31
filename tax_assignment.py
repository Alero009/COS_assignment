# Rate percentages
rates = [0.10, 0.15, 0.25, 0.28, 0.33, 0.35]

# Using a list of lists for the brackets is the easiest way to handle this.
# Each row corresponds to a filing status:
# 0: Single
# 1: Married Filing Jointly or Qualifying Widow(er)
# 2: Married Filing Separately
# 3: Head of Household
# Note: These are just the upper cut-off numbers for the first 5 brackets.
brackets = [
    [8350, 33950, 82250, 171550, 372950],
    [16700, 67900, 137050, 208850, 372950],
    [8350, 33950, 68525, 104425, 186475],
    [11950, 45500, 117450, 190200, 372950]
]

# Get inputs from the user
print("Enter 0 for single filers, 1 for married filing jointly or qualified widow(er),")
print("2 for married filing separately, and 3 for head of household.")

status = int(input("Enter the filing status: "))
income = float(input("Enter the taxable income: "))

# Check for valid status
if status < 0 or status > 3:
    print("Invalid filing status entered.")
else:
    # Select the right list of limits based on status
    my_limits = brackets[status]
    
    tax = 0.0
    previous_limit = 0.0
    income_remaining = income

    # Loop through the first 5 brackets
    for i in range(5):
        current_limit = my_limits[i]
        rate = rates[i]
        
        # Calculate how much fits in this bracket
        bracket_range = current_limit - previous_limit
        
        if income > current_limit:
            # Income fills this whole bracket
            tax = tax + (bracket_range * rate)
            previous_limit = current_limit
        else:
            # Income ends in this bracket
            tax = tax + ((income - previous_limit) * rate)
            income_remaining = 0 # All income is taxed
            break # Stop the loop
            
    # Handle the 35% bracket (anything left over above the last limit)
    if income > my_limits[4]:
        tax = tax + ((income - my_limits[4]) * rates[5])

    print("Tax is: $", format(tax, ",.2f"), sep="")