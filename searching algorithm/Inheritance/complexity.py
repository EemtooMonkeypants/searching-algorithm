# for i in range(5):
#     print(i)
#     #time complexity is O(n)
for i in range(n):
    for j in range(n):
        print(i, j)
# Outer loop runs n times.
# Inner loop runs n times.
# Total steps = n × n = n²
# Time Complexity = O(n²)
#space complexity
# Example 1: Single Variable
x = 10
# Only one variable is used.
# 👉 Space Complexity = O(1) (Constant space)
# Example 2: List Storage
arr = []
for i in range(n):
arr.append(i)
# List grows with input size.
#  Space Complexity = O(n)

# We usually write complexity using Big-O Notation:
# O(1)
# O(n)
# O(n²)
# O(log n)