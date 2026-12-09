
# Name: Miguel Garcia
# Course: CMP-131
# Week: 9
# Lab: 1
# Assignment: Celsius Temperature Table

# Convert Fahrenheit to Celsius
def celsius(fahrenheit):
    temperature = (5 / 9) * (fahrenheit - 32)
    return temperature

# Main function
def main():
    print("Celsius Temperature Table")
    print("Fahrenheit\tCelsius")

    # Calculate and display temperatures
    for fahrenheit in range(0, 21):
        temperature = celsius(fahrenheit)
        print(f"{fahrenheit}\t\t{temperature:.2f}")

main()
