# Indivudal Variables

person1_name = 'Mary Gallagher'
person2_name = 'John Sanin (?)'
person1_age = 18
person2_age = 19
# Lists

names = ['Mary Gallagher', 'John Sanin(?)', 'Anthony Clark', 'Margaret Farrell']
ages = [28, 19, 60, 30]
professions = ['married', 'laborer', 'laborer', 'widow']
# Dictionary
# Key-Value
# A dictionary is made up of “key”-“value” pairs, which are separated by a colon : and separated from other key-value pairs by a comma ,. A dictionary is always enclosed by curly brackets {}.
person1 = {"name": "Mary Gallagher",
             "age": 28,
             "profession": "married"}

print(type(person1))
print(person1.keys())
print(person1.values())

person2 = {"name": "John Sanin(?)",
             "age": 19,
             "profession": "laborer"}

print(person2)

#Access Items
# You can access a value in a dictionary by using square brackets [] and its key name (kind of like how we indexed a string or a list).
print(person1["name"])
print(person1["age"])
print(person1["profession"])

# Change Item
# You can change a value in a dictionary by re-assigning a new value to a dictionary key.
person1["age"] = 100
print(person1)
person1['profession'] = 'spinster'
print(person1)

# Nested Dictionary
# You can also nest a dictionary inside another dictionary.
bellevue_people = {
                "person1":
                  {"name": "Mary Gallagher",
                   "age": 28,
                   "profession": "married"},
                "person2":
                  {"name": "John Sanin(?)",
                   "age": 19,
                   "profession": "laborer"}
                }

print(bellevue_people)
print(bellevue_people['person1'])
print(bellevue_people['person1']['name'])
print(bellevue_people['person2'])
print(bellevue_people['person2']['age'])


# Iterate Through Dictionary
for person in bellevue_people.keys():
    print(person)


for person in bellevue_people.values():
    print(person)


for person in bellevue_people.values():
    if person['age'] > 20:
        name = person['name']
        age = person['age']
        print(f'{name} is more than 20 years old. She is {age}.')


for person in bellevue_people.items():
    print(person)