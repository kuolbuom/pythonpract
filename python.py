
import re
from collections import Counter


def split_into_words(any_chunk_of_text):
    lowercase_text = any_chunk_of_text.lower()
    split_words = re.split(r"\W+", lowercase_text)
    return split_words


with open(
    file='texts/literature/The-Yellow-Wallpaper_Charlotte-Perkins-Gilman.txt',
    mode='r',
    encoding='utf-8'
) as file:

    full_text = file.read()

number_of_desired_words = 40

stopwords = [
    'i', 'me', 'my', 'myself', 'we', 'our', 'ours', 'ourselves',
    'you', 'your', 'yours', 'yourself', 'yourselves', 'he', 'him',
    'his', 'himself', 'she', 'her', 'hers', 'herself', 'it', 'its',
    'itself', 'they', 'them', 'their', 'theirs', 'themselves',
    'what', 'which', 'who', 'whom', 'this', 'that', 'these', 'those',
    'am', 'is', 'are', 'was', 'were', 'be', 'been', 'being', 'have',
    'has', 'had', 'having', 'do', 'does', 'did', 'doing', 'a', 'an',
    'the', 'and', 'but', 'if', 'or', 'because', 'as', 'until', 'while',
    'of', 'at', 'by', 'for', 'with', 'about', 'against', 'between',
    'into', 'through', 'during', 'before', 'after', 'above', 'below',
    'to', 'from', 'up', 'down', 'in', 'out', 'on', 'off', 'over',
    'under', 'again', 'further', 'then', 'once', 'here', 'there',
    'when', 'where', 'why', 'how', 'all', 'any', 'both', 'each',
    'few', 'more', 'most', 'other', 'some', 'such', 'no', 'nor',
    'not', 'only', 'own', 'same', 'so', 'than', 'too', 'very', 's',
    't', 'can', 'will', 'just', 'don', 'should', 'now', 've', 'll',
    'amp'
]

all_the_words = split_into_words(full_text)

meaningful_words = [
    word for word in all_the_words
    if word and word not in stopwords
]

meaningful_words_tally = Counter(meaningful_words)

most_frequent_meaningful_words = (
    meaningful_words_tally.most_common(number_of_desired_words)
)

most_frequent_meaningful_words

for word, count in most_frequent_meaningful_words:
    print(f'{word}: {count}')
# import re
# from collections import Counter
# from pathlib import Path


# def split_into_words(any_chunk_of_text):
#     lowercase_text = any_chunk_of_text.lower()
#     return re.split(r"\W+", lowercase_text)


# filepath_of_text = (
#     Path(__file__).resolve().parent
#     / "texts"
#     / "literature"
#     / "The-Yellow-Wallpaper_Charlotte-Perkins-Gilman.txt"
# )
# number_of_desired_words = 40

# stopwords = ['i', 'me', 'my', 'myself', 'we', 'our', 'ours', 'ourselves', 'you', 'your', 'yours',
#  'yourself', 'yourselves', 'he', 'him', 'his', 'himself', 'she', 'her', 'hers',
#  'herself', 'it', 'its', 'itself', 'they', 'them', 'their', 'theirs', 'themselves',
#  'what', 'which', 'who', 'whom', 'this', 'that', 'these', 'those', 'am', 'is', 'are',
#  'was', 'were', 'be', 'been', 'being', 'have', 'has', 'had', 'having', 'do', 'does',
#  'did', 'doing', 'a', 'an', 'the', 'and', 'but', 'if', 'or', 'because', 'as', 'until',
#  'while', 'of', 'at', 'by', 'for', 'with', 'about', 'against', 'between', 'into',
#  'through', 'during', 'before', 'after', 'above', 'below', 'to', 'from', 'up', 'down',
#  'in', 'out', 'on', 'off', 'over', 'under', 'again', 'further', 'then', 'once', 'here',
#  'there', 'when', 'where', 'why', 'how', 'all', 'any', 'both', 'each', 'few', 'more',
#  'most', 'other', 'some', 'such', 'no', 'nor', 'not', 'only', 'own', 'same', 'so',
#  'than', 'too', 'very', 's', 't', 'can', 'will', 'just', 'don', 'should', 'now', 've', 'll', 'amp']


# if __name__ == "__main__":
#     full_text = filepath_of_text.read_text(encoding="utf-8")
#     if not full_text.strip():
#         raise ValueError(f"The input text file is empty: {filepath_of_text}")

#     all_the_words = split_into_words(full_text)
#     meaningful_words = [
#         word
#         for word in all_the_words
#         if word and word not in stopwords
#     ]
#     meaningful_words_tally = Counter(meaningful_words)
#     most_frequent_meaningful_words = meaningful_words_tally.most_common(
#         number_of_desired_words
#     )

#     for word, count in most_frequent_meaningful_words:
#         print(f"{word}: {count}")


        
        
name = 'kuol buom' #Your code here
age = 37 #Your code here
home_town = 'Bentiu' #Your code here
favorite_food = 'walwal'#Your code here
dog_years_age = age * 7.5 #Your code here * 7.5 
student = True #boolean
favorite_movie = 'The Godfather' #Your code here

#printing the variables
print(f'✨This is...{name}!✨')
print(f"""{name} likes {favorite_food} and once lived in {home_town}.
{name} is {age} years old, which is {dog_years_age} in dog years.
The statement "{name} is a student" is {student}.
{name}'s favorite movie is {favorite_movie}.
""")

#changes upercase to lowercase
print(("I am really very quiet").lower())
#changes lowercase to uppercase
print(("I am really very quiet").upper())

#slicing a string
slice_string = "I am really very quiet"
print(slice_string[2:11])  # Output: "am really"

#replacing a substring
first_line = "I am really very quiet"

print(first_line.replace("I am", "am I"))  # Output: "am I really very quiet"

last_line = "I am really very quiet"
print(last_line.replace("quiet", "loud!")) 
#Split String By a Delimiter
sentence = "I am really very quiet" 
words = sentence.split()  # Output: ["I", "am", "really", "very", "quiet"]  

print(words)

# Join Strings By a Delimiter
words = ["I", "am", "really", "very", "quiet"]
sentence = " ".join(words)  # Output: "I am really very quiet"
print(sentence)

#Extract Parts of a String
sentence = "I am really very quiet"
print(sentence[0])  # Output: "I"
print(sentence[1])  # Output: " "
print(sentence[2])  # Output: "a"
print(sentence[3])  # Output: "m"


#String Methods
sentence = "I am really very quiet"
print(sentence.upper())  # Output: "I AM REALLY VERY QUIET"
print(sentence.lower())  # Output: "i am really very quiet"
print(sentence.title())  # Output: "I Am Really Very Quiet"
print(sentence.strip())  # Output: "I am really very quiet"
print(sentence.replace("quiet", "loud!"))  # Output: "I am really very loud!"
print(sentence.split())  # Output: ["I", "am", "really", "very", "quiet"]
print(sentence.startswith("I am"))  # Output: True
print(sentence.endswith("quiet"))  # Output: True
print(sentence.isspace())  # Output: False
print(sentence.find("really"))  # Output: 5
print(sentence.count("very"))  # Output: 1
print(sentence.isalpha())  # Output: False
print(sentence.isdigit())  # Output: False
print(sentence.isalnum())  # Output: False
print(sentence.islower())  # Output: False
print(sentence.isupper())  # Output: False
print(sentence.isprintable())  # Output: True
print(sentence.isascii())  # Output: True
print(sentence.isidentifier())  # Output: False
print(sentence.isnumeric())  # Output: False
print(sentence.isdecimal())  # Output: False
print(sentence.isdigit())  # Output: False
print(sentence.isalpha())  # Output: False


#Open a Text File
open('sample-file.txt', encoding='utf-8')
#Read a Text File
open('sample-file.txt', mode='r', encoding='utf-8').read()

#Write a Text File
#open('a-new-file.txt', mode='w', encoding='utf-8')
#open('a-new-file.txt', mode='w', encoding='utf-8').write('I just wrote this to a text file. Alright!')
with open("sample-file.txt", mode="w", encoding="utf-8") as file:
    file.write("I just wrote this to a text file. Alright! é")

with open("sample-file.txt", encoding="utf-8") as file:
    print(file.read())

    #Adding (UTF-8) Encoding
#Look what happens if we read in the exact same text with a different encoding.
with open("sample-file.txt", encoding="iso-8859-1") as file:
    sample_text_iso = file.read()
    print(sample_text_iso)
#You don’t see a difference because sample-file.txt currently contains only basic English characters. Those characters are represented the same way in UTF-8 and ISO-8859-1.

#To see the difference, add a non-ASCII character such as é to the file, save it as UTF-8, and read it using both encodings. ISO-8859-1 will misread the UTF-8 bytes—for example, Café may appear as CafÃ©.

#Character Encoding
encoding='utf-8'

#Why do we need to include encoding='utf-8' to open our text file? Well, UTF-8 is a character encoding (a specific kind of Unicode). We need to specify a character encoding because — gasp! — computers don’t actually know what text is. Character encodings are systems that map characters to numbers. Each character is given a specific ID number. This way, computers can actually read and understand characters.

#You can check any characters’ “code point,” or place in the Unicode universe, with the function ord()
print(ord("a"))#output: 97
print(ord("💩"))#output: 128169
print(ord("ত"))#output: 2468
print(ord("!"))#output: 33
print(ord("A"))#output: 65
print(ord("Z"))#output: 90



# with open('sample-character-encoding.txt', encoding='utf-8') as file:
#     sample_text_default = file.read()

# print(sample_text_default)

#Debugging Tip
#If you’re trying to read or analyze a text file, and it looks kind of weird, it’s likely an encoding error:

sample_text_iso = open('sample-character-encoding.txt', encoding='iso-8859-1').read()
print(sample_text_iso)
# ***
# This is an example of curly quotation marks:
# âShe said, âI wonât bungle the encoding!ââ
# ***

# ***
# This is an example of an emoji:
# ð©
# ***

# ***
# This is an example of Bengali:
# à¦à¦¦à¦¿à¦¤à§à¦¯ à¦®à§à¦à§à¦ªà¦¾à¦§à§à¦¯à¦¾à¦¯à¦¼ à¦ªà§à¦ª à¦à¦¾à¦à¦ª à¦à¦°à¦¤à§ à¦ªà¦¾à¦°à§à¦¨ à¦¤à¦¬à§ à¦¤à¦¾à¦à¦° à¦¨à¦¾à¦® à¦¬à¦¾à¦¨à¦¾à¦¨ à¦à¦°à¦¤à§ à¦ªà¦¾à¦°à¦¬à§à¦¨ à¦¨à¦¾
# (Aditya Mukerjee can type poop but cannot spell his own name)
# ***

# ***This is an example of Russian:
# ÐÐ¾Ð²Ð¾ÑÐ¸Ð»Ð¸, ÑÑÐ¾ Ð½Ð° Ð½Ð°Ð±ÐµÑÐµÐ¶Ð½Ð¾Ð¹ Ð¿Ð¾ÑÐ²Ð¸Ð»Ð¾ÑÑ Ð½Ð¾Ð²Ð¾Ðµ Ð»Ð¸ÑÐ¾: Ð´Ð°Ð¼Ð° Ñ ÑÐ¾Ð±Ð°ÑÐºÐ¾Ð¹.
# (It was said that a new person had appeared on the sea-front: a lady with a little dog.)

# ***
# This is an example of Chinese:
# å¦ææä»¬æ³å­¦ä¹ ä¸­æç­ç¯å°è¯´æä¹åï¼
# (What if we want to study Chinese short stories?)
# ***
# As David C. Zentgraf writes in his useful blog post about character encoding:

# If you open a document and it looks like this [see garbled stuff above], there’s one and only one reason for it: Your text editor, browser, word processor or whatever else that’s trying to read the document is assuming the wrong encoding. That’s all. The document is not broken…there’s no magic you need to perform, you simply need to select the right encoding to display the document.

# No magic! Just double check the encoding.


#More Advanced: Open and Read All Files in a Directory

#Import Path library
from pathlib import Path
directory_path = 'sample-directory'
#Loop through any file in the directory with the star * character, which matches anything
for filepath in Path(directory_path).glob('*'):
    print(filepath)
#sample-directory/.ipynb_checkpoints
#sample-directory/01-sample-file.txt
#sample-directory/02-sample-file.txt
#sample-directory/03.py

#Loop through just text files in the directory with *.txt, which matches only files that end with “.txt”
for filepath in Path(directory_path).glob('*.txt'):
    print(open(filepath, encoding='utf-8').read())

#Here's the contents of the first file!
#Here's the contents of the second file!


# Comparisons & Conditionals
# Note: You can explore the associated workbook for this chapter in the cloud.

# Writing Python code is a lot like writing a list of detailed instructions to the computer. Most of the time you will be asking the computer to perform certain tasks if certain conditions are met. For example:

# If a person in the dataset is older than 30, then print out their name

# If a tweet contains the phrase “ok boomer,” then automatically retweet it

# If Beyoncé is a Grammy award-winner, then say “Congratulations, Beyoncé!

# Here’s how we would write out this last example in Python code:

beyonce = "Grammy award-winner"
if beyonce == "Grammy award-winner":
    print("Congratulations, Beyonce!")
#Congratulations, Beyonce!
# There are two important Python elements present in the code above: a comparison and a conditional. We compared whether the variable beyonce is equal to the value "Grammy award-winner". Then we printed “Congratulations” if this condition was True.


# Comparisons
# There are many ways that we can compare values with Python, such as equals (==), not equals (!=), greater than (>), less than (<), greater than or equal to (>=), or less than or equal to (<=).

# Comparison Operator    # Explanation

# x == y                # True if x is equal to y

# x != y                # True if x is not equal to y

# x > y                 # True if x is greater than y

# x < y                 # True if x is less than y

# x >= y                # True if x is greater than or equal to y

# x <= y                # True if x is less than or equal to y`


# Greater Than
# Is the variable person1 greater than person1?

person1 = 30
person2 = 30.5
person = person1 > person2
print(person)


# Not Equals
# Is the variable person1 not equal to person1?

person1 = 30
person2 = 30.5
person1 != person2

print(person1 != person2)

# Show code cell output
# We can also combine values and compare them. We can check to see if x and y are both True or if either x or y is True.

# Logical Operator   # Explanation

# x and y            # True if x and y are both True

# x or y             # True if either x or y is True

# not x             # True if is x is not True


# And
# What will happen if we check whether person1 > 30 and person2 > 30?

person1 = 30
person2 = 30.5
person1 > 30 and person2 > 30
comporison = person1 > 30 and person2 > 30
print(comporison)
# Show code cell output
# The boolean answer is False because person1 is not greater than 30 (person1 is exactly 30) even though person2 is greater than 30. The and requires that both conditions are True.

person1 = 30
person2 = 30.5
print(person1 >= 30 and person2 >= 30)
# True
# The boolean answer is True because person1 is greater than or equal to 30 and person2 is greater or equal to 30. The and requires that both conditions are True.

# Or
# What will happen if we check whether person1 > 30 or person2 > 30?

person1 = 30
person2 = 30.5
print(person1 > 30 or person2 > 30)
# Show code cell output
# The boolean answer is True because person2 is greater than 30. The or requires that only one of the conditions is true.


# If Statement
# An if statement is an instruction to do something if a particular condition is met.

# A common conditional will consist of two lines:

# On the first line, you type the English word if followed by an expression and then a colon (:)

# On the second line, you indent and write an instruction or “statement” to be completed if the condition is met

beyonce = "Grammy award-winner"
if beyonce == "Grammy award-winner":
    print("Congratulations, Beyonce!, by if statement")
# Show code cell output
# Python is picky about how you format if statements. Look what happens if we forget to tab over on the second line or if we forget the colon:

# if beyonce == "Grammy award-winner":
# print("Congratulations, Beyonce!")
# Show code cell output
# if beyonce == "Grammy award-winner"
#     print("Congratulations, Beyonce!")
# Show code cell output


# Else Statement
# You can add even more complexity in a conditional by adding an else statement. This will instruct the program to do something in case the condition is not met. An else comes after an if statement and should be formatted it the same way.

beyonce = "not a Grammy award-winner this year"
if beyonce == "Grammy award-winner":
    print("Congratulations, Beyonce!")
else:
    print("They messed up, Beyonce.")


# Elif Statement
# Sometimes you want even more nuance to respond to slightly different conditions. For example, if Beyonce was nominated for a Grammy but didn’t win, then we might want to express a slightly different sentiment than if she won or was not nominated at all.

# You can add in this nuance with an elif statement, short for else if. The computer will evaluate the first if statement. If that statement is not True, it will then evaluate the elif statement.

beyonce = "Grammy award-nominee"
if beyonce == "Grammy award-winner":
    print("Congratulations, Beyonce!")
elif beyonce == "Grammy award-nominee":
    print("Ok well at least they nominated you, Beyonce.")
else:
    print("They messed up, Beyonce.")
# Show code cell output

date_in = '1847-04-17'
first_name = 'Mary'
last_name = 'Gallagher'
age = 28.0
disease = 'recent emigrant'
profession = 'married'
gender = 'f'
children = 'Child Alana 10 days'

# Exercise 1

person1_name = 'Mary'
person1_age = 28.0
person1_diseaes = 'recent emigrant'
person1_profession = 'married'
person1_gender = 'f'
person1_child_status = 'Child Alana 10 days'

# Write an if statement that reports whether person1_age is less than 30 years old

if person1_age < 30 :
    print('Person is less than 30 years old.')


# Exercise 2
# Write an if statement that reports whether person1_profession is “married”

if person1_profession == 'married':
    print('Person is married.')



# Exercise 3
# Write an if statement that reports whether person1_age is less than 30 years old and person1_profession is “married”

if person1_age < 30 or person1_profession == 'married' :
    print('Person is less than 30 years old and married.')


# Exercise 4
person2_name = 'Anthony Clark'
person2_age = 60
person2_disease = 'recent emigrant'
person2_profession = 'laborer'
person2_gender = 'm'
person2_child_status = 'Charles Riley afed 10 days'
# Combine anif statement with an else statement that will report whether person2_age is less than 30 years old or, if not, more than 30 years old

if person2_age < 30 :
    print('Person is less than 30 years old.')
else:
    print('Person is more than 30 years old.')


# Exercise 5
person3_name = 'Margaret Farrell'
person3_age = 30
person3_disease = 'recent emigrant'
person3_profession = 'widow'
person3_gender = 'w'
person3_child_status = ''
# Add an elif statement that reports whether person3_age is exactly 30 years old

if person3_age < 30:
    print('Person is less than 30 years old.')
elif person3_age <= 30 :
    print('Person is exactly 30 years old.')
else:
    print('Person is more than 30 years old.')
# Person is exactly 30 years old.


# Exercise 6
person1_child_status = 'Child Alana 10 days'
person3_child_status = ''
# Write an if statement that will report whether person1_child_status includes children

if person1_child_status == 'Child Alana 10 days':
    print('Person has children.')
# Person has children.


# Exercise 7
# Write a single if statement that will accurately report whether person1_child_status includes children and if person3_child_status includes children

# Hint 
# Think about how you might use the != operator!

# And remember that there’s a difference between quotation marks with no space '' and quotation marks with a space' '. Python is picky!

# Yes. Your code checks person1_child_status against its exact text, then checks person2—but the exercise asks about person3. The hint suggests checking whether each value is empty: '' means no children; a non-empty string means children are recorded.

# With the values currently in your file (person1 has a child listed and person3 is empty), one if statement could be:


# if person1_child_status == 'Child Alana 10 days':
#     print('Person has children.')
# if person2_child_status == 'Charles Riley afed 10 days':
#     print('Person has children.')

if person1_child_status != '' and person3_child_status == '':
    print('Person 1 has children; Person 3 does not.')


# Excerise 8
person1_profession = 'married'
# Write a conditional that will report whether person1_profession is “married,” “laborer,” “widow,” or “unknown profession.” Then test your code by reassigning the variable as indicated below.

if person1_profession == 'married':
    print('Person is married.')
elif person1_profession == 'laborer':
    print('Person is a laborer.')
elif person1_profession == 'widow':
    print('Person is a widow.')
else:
    print('Person has unknown profession.')
# Person is married.
person1_profession = 'laborer'
if person1_profession == 'married':
    print('Person is married.')
elif person1_profession == 'laborer':
    print('Person is a laborer.')
elif person1_profession == 'widow':
    print('Person is a widow.')
else:
    print('Person has unknown profession.')
# Person is a laborer.
person1_profession = 'student'
if person1_profession == 'married':
    print('Person is married.')
elif person1_profession == 'laborer':
    print('Person is a laborer.')
elif person1_profession == 'widow':
    print('Person is a widow.')
else:
    print('Person has unknown profession.')
# Person has unknown profession.


# Exercise 9
person4_name = 'John Sanin(?)'
# Some of the Irish immigrants’ names have question marks after them. Let’s clean up some of the data and remove the question marks.

# You can use the Python keyword in to test whether a string appears within another string. Print person4_name with the question mark and parentheses removed.

# Hint

# Remember the string method .replace()?

if "(?)" in person4_name:
    print(person4_name.replace("(?)", ""))
# if "(?)" in person2_name:
    # Your code here
# John Sanin

# Exercise 10
# In a few sentences, discuss the following dilemma. Python doesn’t understand the historical context or human meaning behind data. What consequences might this incomprehension have on our society? How can we be sure to preserve the historical context and human meaning behind data when we are working with Python?

#Python can sort and analyze data, but it cannot understand the people, history, or circumstances behind the numbers. If we treat its results as objective truth, we may reinforce old biases, misrepresent people, or make harmful decisions based on incomplete information.

#  To preserve meaning, we should learn how the data was collected, document its limits and historical context, question how categories are defined, and listen to the people represented by it.