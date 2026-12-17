# Lists
# In the previous lesson, we used individual variables to represent some of the demographic information about the 19th century Irish immigrants featured in the Bellevue Almshouse data, such as names.

person1_name = 'Marry Gallagher'
person2_name = 'John Sanin (?)'

# It’s typically more useful, however, to create a collection of values rather than individual variables.

# One of the most common Python data collections is a list. By using a list, we can put the names of the people featured in the dataset into a single collection.

names = ['Mary Gallagher', 'John Sanin(?)', 'Anthony Clark', 'Margaret Farrell']
print(names)

# A list is always enclosed by square brackets [] and accepts items in a row separated by commas (,). A list can contain any combination of Python data types.

ages = [28, 19, 60, 30]
print(ages)

# Index
# You can index a list like you would index a string.

# For example, if we wanted to pull out the first item in our names list, we could put square brackets and our desired index number immediately after the list. Just like with strings, the Python index begins with 0.

print(names[0])
print(ages[0])

# You can also reverse index a list.

print(names[-1])

# Slice
# You can also slice lists like you can slice a string.

more_names = ['Unity', 'Catherine', 'Thomas', 'William', 'Patrick',
              'Mary Anne', 'Morris', 'Michael', 'Ellen', 'James']

# The full notation and options for slicing a list are as follows:

# your_list[start:stop:step]

# By putting specific index numbers between these colons, you can slice the list at certain starting and stopping points, and you can also “step” by different amounts—that is, you can jump by a certain number through the list and only take every nth item in the list (e.g. every 3rd item).

# Slice                          # Explanation                                    # Output

#  more_names[:2]                # Slice list up to 2nd item                      # ['Unity', 'Catherine']
#  more_names[2:]                # Slice from 2nd item to end of list             # ['Thomas',
                                                                                  #  'William',
                                                                                  #  'Patrick',
                                                                                  #  'Mary Anne',
                                                                                  #  'Morris',
                                                                                  #  'Michael',
                                                                                  #  'Ellen',
                                                                                  #  'James']
#  more_names[::3]               # Slice from 0 to end of list, stepping by 3     # ['Unity', 
                                                                                  # 'William',                       
                                                                                  # 'Morris', 'James']


# Start
# Here’s how we would slice the list starting from the 2nd item of the list until the end.
print(more_names[2:])

# Reverse
# Because we can reverse index a list from the end to the beginning, we can also slice a list by starting from the 2nd to last item until the end.
print(more_names[-2:])

# Stop
# Here’s how we would slice the list starting from 0 and ending at the 2nd item in the list.
print(more_names[:2])
# You might imagine the above as:

# more_names[start=0:stop=2:step=none]

# Step
# You can also index by a certain number of steps.

# Here’s how we could index every third item in the list.

print(more_names[::3])

# ['Unity', 'William', 'Morris', 'James']
# You might imagine the above as:

# more_names[start=0:stop=0:step=3]


# List Methods
# Lists also have a number of special methods that can be used with them, such as a method for adding items to a list.

# List Method                           # Explanation

# list.append(another_item)             # adds new item to end of list

# list.extend(another_list)             # adds items from another_list to list

# list.remove(item)                     # removes first instance of item

# list.sort(reverse=False)              # sort the order of list

# list.reverse()                        # reverses order of list


# Add Items To List

names.append("Lawrence Feeney")

print(names)

# Sort List

# List Method                     # Explanation

# list.sort(reverse=False)        # sort the order of list

names.sort()
print(names)
ages.sort()
print(ages)
ages.sort(reverse=True)
print(ages)


# Extend List With Another List

# List Method                        # Explanation

# list.extend(another_list)          # adds items from another_list to list

names.extend(ages)
print(names)


# For Loops
# One of the best ways to work with a list is with for loops. This is a way of considering each item in the list or “iterating” through the list.
names = ['Mary Gallagher', 'John Sanin(?)', 'Anthony Clark', 'Margaret Farrell']
for name in names:
     print(f"Persons's name {name}")



ages = [28, 19, 60, 30]

for age in ages:
     if age >= 30:
          print('Person is less than 30 years old')
     else:
          print('Person is more than 30 years old')

for age in ages:
    print(f"multiply individual age by two is = {age * 2}")
# On the first line, you type the English word for, a new variable name for each item in the list, the English word in, the name of the list, and a colon (:)

# On the second line, you indent and write an instruction or “statement” to be completed for each item in the list




# Exercises
professions = ['married', 'laborer', 'widow', 'laborer', ]
child_status = ['Child Alana 10 days', 'Catherine 2 mos', '', 'Charles Riley afed 10 days' ]
gender = ['f', 'm', 'w', 'm']

# Exercise 1
# Extract the second item in the list professions.

# Hint

# Remember that the Python index begins with 0!
print(professions[1])
# 'laborer'

# Exercise 2
# Add the item “spinster” to your professions list, then print the list.

##Your Code Here
professions.append('spinster')
print(professions)
# ['married', 'laborer', 'widow', 'laborer', 'spinster']


# Exercise 3
# Make a for loop that considers each item in the professions list and prints “Person’s profession is ___”

for prof in professions:
     print(f"Person's profession is {prof}")
# Person's profession is married
# Person's profession is laborer
# Person's profession is widow
# Person's profession is laborer
# Person's profession is spinster

# Exercise 4
# Extract the fourth item in the child_status list.

print(child_status[3])
# 'Charles Riley afed 10 days'

# Exercise 5
# Make a for loop that considers each item in the child_status list and prints “Person has child” if the person has a child and “Person does not have child” if not

for childStatus in child_status:
     if childStatus:
          print("Person has child")
     else:
          print("Person does not have child")
# Person has child
# Person has child
# Person does not have child
# Person has child


# Exercise 6
# Add an item to the list gender called “not known”

gender.append('not known')
print(gender)

# Exercise 7
# Make a for loop that considers each item in the gender list and prints “Person is male” if the person is male, “Person is female” if the person is female, and “Person’s gender is not known” if unknown


for item in gender:
     if item == 'm':
          print('Person is male')
     elif item == 'f':
          print('Person is female')
     elif item == 'w':
          print('Person is also female')
     else:
          print('Person is unknown')
 
# Person is female
# Person is male
# Person is male
# Person's gender is not known