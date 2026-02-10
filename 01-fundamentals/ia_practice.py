# Program to detect who is older

# Get ages from the user
age1 = int(input("Enter the age of the first person: "))
age2 = int(input("Enter the age of the second person: "))

# Compare and display who is older
if age1 > age2:
    print("The first person is older.")
elif age2 > age1:
    print("The second person is older.")
else:
    print("Both persons are the same age.")