"""
Create a dictionary representing the population of different cities with keys as city names
and values as population numbers and print it. Remove a city from the dictionary and print
the modified dictionary.
"""

population = {'Kathmandu':1000000,
            'New York':8400000,
            'New Delhi':16700000
            }
# print(dir(population))

for key,values in population.items():
    print(f"{key}:{values}")

population.pop('New York')
# popitem = last ko nikali dincha

print('----Updated values----')
for key,values in population.items():
    print(f"{key}:{values}")