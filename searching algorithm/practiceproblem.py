# Practice 1: The "Contact Finder" (Linear Search)
# Task: Create a program that searches for a specific name in a list of contacts.
# Input: Create a list contacts = ["Alice", "Bob", "Charlie", "David", "Eve"].
# User Input: Ask the user "Who are you looking for?".
# Logic (Linear) Hint (Give if needed):
# Loop through the list from start to end.
# If contacts[i] == user_input, print "Found [Name] at index [i]".
# If the loop finishes without finding it, print "Contact not found".

contacts = ["Alice", "Bob", "Charlie", "David", "Eve"]
target = input("Who are you looking for? ")
found = False
for person in range(len(contacts)):
    if contacts[person] == target:
        print(f'Found {target} at index {person}')
        found = True
        break
if not found:
    print("Contact not found")
        