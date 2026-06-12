"""
Create a list of integers from 1 to 10 and print it. Calculate the sum of all the numbers in
the list and print the result.
"""
list_int = [1,2,3,4,5,6,7,8,9,10]
print(f"List of intergers: {list_int}")

total = 0
for x in list_int:
    total += x

print(f"The sum is {total}")