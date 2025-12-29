print("The US Federal Personal Income Tax Calculator")
status = int(input("Enter filing status (0-single, 1-married joint, 2-married separate, 3-head of household): "))
income = float(input("Enter taxable income: "))

tax = 0

# SINGLE FILER
if status == 0:
    if income <= 8350:
        tax = income * 0.10
    elif income <= 33950:
        tax = (8350 * 0.10) + (income - 8350) * 0.15
    elif income <= 82250:
        tax = (8350 * 0.10) + (25600 * 0.15) + (income - 33950) * 0.25
    else:
        tax = (8350 * 0.10) + (25600 * 0.15) + (48300 * 0.25) + (income - 82250) * 0.28

# MARRIED FILING JOINTLY
elif status == 1:
    if income <= 16700:
        tax = income * 0.10
    elif income <= 67900:
        tax = (16700 * 0.10) + (income - 16700) * 0.15
    else:
        tax = (16700 * 0.10) + (51200 * 0.15) + (income - 67900) * 0.25

# MARRIED FILING SEPARATELY
elif status == 2:
    if income <= 8350:
        tax = income * 0.10
    elif income <= 33950:
        tax = (8350 * 0.10) + (income - 8350) * 0.15
    else:
        tax = (8350 * 0.10) + (25600 * 0.15) + (income - 33950) * 0.25

# HEAD OF HOUSEHOLD
elif status == 3:
    if income <= 11950:
        tax = income * 0.10
    elif income <= 45500:
        tax = (11950 * 0.10) + (income - 11950) * 0.15
    else:
        tax = (11950 * 0.10) + (33550 * 0.15) + (income - 45500) * 0.25

else:
    print("Invalid filing status")

print("Total tax is: $", round(tax, 2))
