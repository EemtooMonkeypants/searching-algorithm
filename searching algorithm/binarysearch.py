# Algorithm: Binary Search
# Start
# Take a sorted list of numbers
# Set two positions:
# Start index = 0
# End index = last position of the list
# Find the middle element
# If the middle element equals the target → Number found
# If the target is smaller than the middle element → search left half
# If the target is greater than the middle element → search right half
# Repeat until the number is found or the search area becomes empty
# End

list1 = [3, 5, 8, 10, 13, 17, 20, 25]
target = 10
startindex = 0
endindex = len(list1)-1
found = False

while startindex <= endindex:
    middle = (startindex + endindex)//2
    if list1[middle] == target:
        print("Number found")
        found = True
        break
    elif target < list1[middle]:
        endindex = middle -1
    else:
        startindex = middle +1
if not found:
    print("Number not found")
