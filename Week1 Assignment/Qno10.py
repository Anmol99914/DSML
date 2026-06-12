"""
Create a dictionary containing the names of fruits as keys and their corresponding colors
as values and print it. Add a new fruit-color pair to the dictionary and print the updated
dictionary
"""
fruits = {'Mango':'Yellow',
        'Strawberry': 'Red',
        'Watermelon':'Green'
          }

for key,values in fruits.items():
    print(f"{key}:{values}")

fruits['Dragon Fruit'] = 'Pink'
print('-----Updated dictionary----')
print(fruits)