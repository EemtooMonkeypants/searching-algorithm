# step 1:Identify number
# step 2: Divide number by 2
# step 3: check if number/2 has remainder
# step 4: if true, odd
# step 5: if false, even

# Algorithm: Find the Largest Number from Three Numbers
# Step-by-Step Algorithm
# Start
# Ask the user to enter the first number
# Ask the user to enter the second number
# Ask the user to enter the third number
# Compare the three numbers
# If the first number is greater than the second and third, print First number is the largest
# Else if the second number is greater than the first and third, print Second number is the largest
# Otherwise, print Third number is the largest
# End

firstnum = int(input("Enter the first number: "))
secondnum = int(input("Enter the second number: "))
thirdnum = int(input("Enter the third number: "))

if firstnum > secondnum and thirdnum:
    print("First number is the largest")
elif secondnum > firstnum and thirdnum:
    print("Second number is the largest.")
else:
    print("Third number is the largest.")