"""
Create a dictionary representing the information of a book with keys "title", "author", and
"year" and print it. Update the year of the book and print the updated dictionary.
"""

book = {'title':'Heartstopper',
        'author': 'Alice Oseman',
        'year':2018
        }

for key,values in book.items():
    print(f"{key}:{values}")

book['year'] = 2019

print('-----Updated dictionary-----')
print(book)