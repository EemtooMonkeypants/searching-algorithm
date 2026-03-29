# Algorithm: Search a Number in a List
# Start
# Create a list of numbers → [3, 7, 2, 9, 5]
# Choose the number to search (target) → 9
# Check each number in the list one by one
# If the current number is equal to the target number
# Print "Found the number!"
# Stop searching
# End

list1 = [3, 7, 2, 9, 5]
target = 9
for num in list1:
    if num == target:
        print("Found the number!")
        break