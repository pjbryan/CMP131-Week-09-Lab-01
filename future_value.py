# PJ Bryan
# CMP-131-80230
# Week 09
# Lab 01
# Assignment 09
# 11/06/2026

# Program table and dividers
divider1 = "*******************"
divider2 = "---------------------------"
print ("FUTURE VALUE", divider1)

# Calculate the account's future value
def futureValue(presentValue, monthlyRate, months):
    futureValueResult = presentValue * (1 + monthlyRate) ** months
    return futureValueResult

# Main function
def main():
    print("FUTURE VALUE", divider1)

    # Collect user input for my variables
    presentValue = float(input("Enter the present value: $"))
    if presentValue < 0:
        print("Error! Present value cannot be negative.")
        return

    ratePercent = float(input("Enter the monthly interest rate (%): "))
    if ratePercent < 0:
        print("Error! Interest rate cannot be negative.")
        return

    months = int(input("Enter the number of months: "))
    if months <= 0:
        print("Error! Number of months must be greater than zero.")
        return

    # Convert the percentage to a decimal and calculate future value.
    monthlyRate = ratePercent / 100
    futureValueResult = futureValue(presentValue, monthlyRate, months)

    # Display account details and calculations
    print(divider2)
    print("ACCOUNT SUMMARY")
    print(f"Present value:         ${presentValue:,.2f}")
    print(f"Monthly interest rate: {ratePercent:.2f}%")
    print(f"Number of months:      {months}")
    print(f"Future value:          ${futureValueResult:,.2f}")
    print(divider2)


main()