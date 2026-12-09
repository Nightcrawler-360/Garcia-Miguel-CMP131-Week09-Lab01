
# Name: Miguel Garcia
# Course: CMP-131
# Week: 9
# Lab: 1
# Assignment: Future Value
# Date: 12/08/2026

# Calculate future value
def futureValue(present_value, interest_rate, months):
    future_value = present_value * (1 + interest_rate) ** months
    return future_value

# Main function
def main():
    print("Future Value")

    # Get user input
    present_value = float(input("Enter present value: $"))
    interest_rate = float(input("Enter monthly interest rate (%): "))
    months = int(input("Enter number of months: "))

    # Validate input
    if present_value < 0 or interest_rate < 0 or months <= 0:
        print("Invalid input.")
    else:
        # Convert percentage to decimal
        decimal_rate = interest_rate / 100

        # Call function
        future_value = futureValue(present_value, decimal_rate, months)

        # Display results
        print()
        print("Account Summary")
        print(f"Present Value: ${present_value:.2f}")
        print(f"Monthly Interest Rate: {interest_rate}%")
        print(f"Number of Months: {months}")
        print(f"Future Value: ${future_value:.2f}")

main()
