# In the previous lesson, we learned how to make, manipulate, and iterate through lists, an important Python collection type. In this lesson, we’re going to keep practicing and learn how to:

# build lists with for loops

# create a running index of items in a list with enumerate()

# create one-line for loops with list comprehensions

# zip lists together withzip()

# easily count items in a list

# These tools can help us:

# identify how many times a certain value appears in the data (e.g., the so-called disease “recent emigrant”)

# programatically change all blank values in the data (e.g., from a blank to “no disease recorded”)

# find the most and least common values in the data (e.g., most common “diseases” or professions)


# Example Lists

# Here are the four lists with sample data from the Bellevue Almshouse dataset. Each item in each list corresponds to a single row from the dataset. You might imagine how the code in this lesson might apply to the entire dataset or to other large datasets.

first_names = ['Unity', 'Catherine', 'Thomas', 'William', 'Patrick', 'Mary Anne', 'Morris',
               'Michael', 'Ellen', 'James', 'Michael', 'Hannah', 'Alexander', 'Mary A', 'Serena?',
               'Margaret', 'Michael', 'Jane', 'Rosanna', 'James', 'Michael', 'John', 'John', 'Mary',
               'Bantel', 'Marcella', 'Arthur', 'Michael', 'Mary', 'Martin']

last_names =  ['Harkin', 'Doyle', 'McDonald', 'Jordan', 'Rouse', 'Keene', 'Brown',
               'McLoughlin', 'Cassidy', 'Whittle', 'Coyle', 'Cullen', 'Cozens', 
               'Maly', 'McGuire', 'Laly', 'Bahan', 'Combs', 'McGovern', 'Gallagher', 
               'Crone', 'Brannon', 'McDonal', 'Atkins', 'Garragan', 'Wood', 'Kelly', 'Galeny', 'Welch', 'Kerly']

diseases = ['', 'recent emigrant', 'sickness', '', '', '', 'destitution', '', 'sickness', '',
            'sickness', 'recent emigrant', '', 'insane', 'recent emigrant', 'insane', '', '',
            'sickness', 'sickness', '', 'syphilis', 'sickness', '', 'recent emigrant', 'destitution',
            'sickness', 'recent emigrant', 'sickness', 'sickness']

ages = ['22', '21', '23', '47', '45', '28', '23', '50', '26', '28', '30', '30', '65', '17', '35',
        '27', '32', '40', '22', '30', '27', '40', '41', '37', '16', '20', '30', '30', '35', '9']

for disease in diseases:
    print(disease)

for x in diseases:
    print(x)



# Enumerate()

# You might want to keep a numerical count or index of items in a list. To print out each item in the list with a corresponding number, you can use the built-in Python function enumerate().

# To access the number that corresponds to each item, you need to unpack two variables instead of just one: number , disease


for number, disease in enumerate(diseases):
    print(number, disease)


for number, disease in enumerate(diseases):
    print(f"Person {number}: {disease}")



# Build a List with a For Loop
# We can also make lists with for loops. Let’s say we wanted to take this list collection and create a new list that only contains the items in the list that match "item we want".

collection = ['item', 'item we want', 'item', 'item', 'item we want']
# To do so, we could make an empty list by assigning empty_list the value of []—that is, a list with nothing inside of it.
# Then, we could use a for loop to iterate through collection. If an item equals "item we want", then we will .append() that item to our previously empty list.

empty_list = []
for item in collection:
    if item == "item we want":
        empty_list.append(item)


print(empty_list)

# to iterate through the list diseases and make a new list with only the items that match "recent emigrant", we could use the same template.
recent_emigrants = []
for disease in diseases:
    if disease == 'recent emigrant':
        recent_emigrants.append(disease)


print(recent_emigrants)

# How many items are in this list? Remember that we can use the len() function to see how many items are in a list.

lists = len(recent_emigrants)
print('lists of',lists, 'items')

# We could also create a new list that revises the old list and transforms blank values into more informative values.

# Below we are iterating through the list diseases. If an item is blank, then we are adding"no disease recorded" to a new updated_diseases list. If an item is not blank, we are simply adding the disease to the new list.

updated_diseases = []
for disease in diseases:
    if disease == '':
        new_disease = 'no disease recorded'
        updated_diseases.append(new_disease)
    else:
        updated_diseases.append(disease)


print(updated_diseases)


# List Comprehensions
# There’s a slightly easier and more compact way to build a list with a for loop called a list comprehension.

# Loop                                        # List Comprehension

# empty_list = []                             empty_list = [item for item in collection if item == 'item we want']                                                                                                 
# for item in collection:
#     if item == "item we want":
#         empty_list.append(item)  
          

empty_list = [item for item in collection if item == 'item we want']
print(empty_list)


# You might think of a list comprehension unfolding in the following order: “the item we want to extract” followed by a flattened for loop.

# To make the list recent_emigrants with a list comprehension, for example, we start with disease — that is, the “item we want to extract” — and followed it up with a flattened for loop.

recent_emigrants = [disease for disease in diseases if disease == 'recent emigrant']
print(recent_emigrants)

# Zip Lists Together
# We can also iterate through multiple lists at the same time by using the zip() function, which basically “zips” the lists together.

# For example, if we wanted to print out each Bellevue Almshouse patient’s first name and their “disease” as recorded by the NYC government, we could zip() the lists together and unpack multiple variables.

for first_name, disease in zip(first_names, updated_diseases):
    print(f"{first_name} // {disease}")



# If you try to zip() a list that is a different length than the other lists, it will only zip to the length of the shortest list.

another_list = ['laborer']
for first_name, last_name, age, disease, list_item in zip(first_names, last_names, ages, updated_diseases, another_list):
    print(f"{first_name} {last_name} // Age {age} // {disease} // {list_item}")



# Count Items In a List or Collection

# If you want to count the items in a list or a collection, you can use the Counter module from the collections library.

# To use this tool, you first need to import it. The import statement is used whenever you want to import an external Python package or library that was written by someone else.

# The from keyword allows us to import a specific module from a larger library — in this case, from collections.

from collections import Counter

# Now that we have Counter imported, we can use it. To count the items in a collection, we simply need to insert a collection inside the Counter() function.

count = Counter(updated_diseases)
print(count)

# Most Common
# To sort this Counter dictionary based on the most commonly occurring items, we can use the .most_common() method.

disease_tally = Counter(updated_diseases)
disease_tally.most_common()

disease_tally2 = Counter(updated_diseases)
selected = disease_tally2.most_common(2)
print('selected', selected)


# Least Common
# We can also select a certain number of the least common items by extracting a slice from the end of list.

least = disease_tally.most_common()[-2:]
[('insane', 2), ('syphilis', 1)]

print('least common', least)



# Exercises
shuffled_professions = ['married', 'married', 'laborer', 'laborer', 'widow', 'married', 'spinster',
                     'laborer', 'spinster', 'laborer', 'spinster', 'spinster', 'married', 'laborer',
                     'laborer', 'spinster', 'laborer', 'laborer', 'laborer', 'laborer', 'laborer', 'spinster',
                     'laborer', 'spinster', 'widow', 'spinster', 'painter', 'laborer', 'weaver', 'laborer']
# Exercise 1
# Make a new list that includes only the items in the list shuffled_professions that matches spinster

newList = []
for spins in shuffled_professions:
    if spins == 'spinster':
        newList.append(spins)


print('new list',newList)


# Exercise 2
# Print out each item in the list shuffled_professions next to an index number

for indexs, items in enumerate(shuffled_professions):
    print(f"'items' {indexs}: {items}" )


# Exercise 3
# Find the most and least common professions in the list shuffled_professions

counts = Counter(shuffled_professions)
counts.most_common()
print('most', counts)

counts2 = Counter(shuffled_professions)
selecteds = counts2.most_common(2)

print('selected shuffled', selecteds)

leasts2 = counts2.most_common()[-2:]
[('painter', 1), ('weaver', 1)]
print('least shuffle', leasts2)

