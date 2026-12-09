
# Name: Miguel Garcia
# Course: CMP-131
# Week: 9
# Lab: 1
# Assignment: Kinetic Energy


# Calculate kinetic energy
def kineticEnergy(mass, velocity):
    energy = 0.5 * mass * velocity ** 2
    return energy

# Main function
def main():
    print("Kinetic Energy")

    # Get user input
    mass = float(input("Enter mass in kilograms: "))
    velocity = float(input("Enter velocity in meters per second: "))

    # Validate input
    if mass < 0 or velocity < 0:
        print("Mass and velocity cannot be negative.")
    else:
        # Call function
        energy = kineticEnergy(mass, velocity)

        # Display results
        print(f"Mass: {mass} kg")
        print(f"Velocity: {velocity} m/s")
        print(f"Kinetic Energy: {energy:.2f} joules")

main()
