# Pandas Basics — Part 1
# Note: You can explore the associated workbook for this chapter in the cloud.

# In this lesson, we’re going to introduce some of the basics of Pandas, a powerful Python library for working with tabular data like CSV files.

# We will cover how to:

# Import Pandas

# Read in a CSV file

# Explore and filter data

# Make simple plots and data visualizations

# Write a CSV file

# Dataset
# The Bellevue Almshouse Dataset
# Nineteenth-century immigration data was produced with the express purpose of reducing people to bodies; bodies to easily quantifiable aspects; and assigning value to those aspects which proved that the marginalized people to who they belonged were worth less than their elite counterparts.

# The dataset that we’re working with in this lesson is the Bellevue Almshouse Dataset, created by historian and DH scholar Anelise Shrout. It includes information about Irish-born immigrants who were admitted to New York City’s Bellevue Almshouse in the 1840s.

# The Bellevue Almshouse was part of New York City’s public health system, a place where poor, sick, homeless, and otherwise marginalized people were sent — sometimes voluntarily and sometimes forcibly. Devastated by widespread famine in Ireland, many Irish people fled their homes for New York City in the 1840s, and many of them ended up in the Bellevue Almshouse.

# We’re using the Bellevue Almshouse Dataset to practice data analysis with Pandas because we want to think deeply about the consequences of reducing human life to data. As Shrout argues in her essay, this data purposely reduced people to bodies and “easily quantifiable aspects” in order to devalue their lives, potentially enacting “both epistemic and physical violence” on them.

# We want to think about how responsible data analysis requires more than just technical tools like Pandas. It also requires an interrogation of the data. Who collected this data? How and why was this data collected? What assumptions are present in this data? What are the consequences of this data in the world? What does this data reflect about the world? For example, Shrout claims that the “Bellevue administrators framed any ailments or difficulties inmates might have had as a consequence of [their immigration] status” — perhaps best exemplified by the fact that a frequent “disease” in the dataset is “recent emigrant.” Below we’re going to explore the prevalence of “recent emigrant” in the data as well as other salient patterns.

# Import Pandas
# Note

# If you installed Python with Anaconda, you should already have Pandas installed. If you did not install Python with Anaconda, see Pandas Installation.

# To use the Pandas library, we first need to import it.

import pandas as pd

# The above import statement not only imports the Pandas library but also gives it an alias or nickname — pd. This alias will save us from having to type out the entire words pandas each time we need to use it. Many Python libraries have commonly used aliases like pd.

# why pandas is complain. Import "pandas" could not be resolved from sourcePylancereportMissingModuleSource
# (module) pandas

# n VS Code, press Ctrl+Shift+P, choose Python: Select Interpreter, and select C:\Users\Student\anaconda3\python.exe. That should resolve the warning. If you want to keep using Python 3.14 instead, install pandas into that interpreter.

# In VS Code, run Python: Select Interpreter → Enter interpreter path, then choose C:\Users\Student\anaconda3\python.exe. Check that the Anaconda interpreter appears in the status bar. Then run Pylance: Restart Language Server.

# To verify, open a new VS Code terminal and run:
# python -c "import sys, pandas; print(sys.executable); print(pandas.__version__)"

# Both commands should point to the Anaconda environment.

# Pylance is now using C:\Users\Student\anaconda3\python.exe, and I verified that interpreter imports pandas 3.0.3.

# Your terminal’s python still points to C:\Python314\python.exe, which doesn’t have pandas. In PowerShell, test Anaconda directly:

# & "C:\Users\Student\anaconda3\python.exe" -c "import sys, pandas; print(sys.executable); print(pandas.__version__)"

# Or use Python: Create Terminal in VS Code to open a terminal for the selected interpreter. If the “binary or unsupported encoding” message appeared when opening python.exe, that’s expected—it’s an executable, not a text file.

# Set Display Settings
# By default, Pandas will display 60 rows and 20 columns. I often change Pandas’ default display settings to show more rows or columns.

pd.options.display.max_rows = 100

print(pd.options.display.max_rows)  # 100

# Read in CSV File
# To read in a CSV file, we will use the function pd.read_csv() and insert the name of our desired file path.

bellevue_df = pd.read_csv('data/bellevue_almshouse_modified.csv', delimiter=",")

# Display Data
# We can display a DataFrame in a Jupyter notebook simply by running a cell with the variable name of the DataFrame.
print(bellevue_df.head())

# There are a few important things to note about the DataFrame displayed here:

# Index

# The bolded ascending numbers in the very left-hand column of the DataFrame is called the Pandas Index. You can select rows based on the Index.

# By default, the Index is a sequence of numbers starting with zero. However, you can change the Index to something else, such as one of the columns in your dataset.

# Truncation

# The DataFrame is truncated, signaled by the ellipses in the middle ... of every column.

# The DataFrame is truncated because we set our default display settings to 100 rows. Anything more than 100 rows will be truncated. To display all the rows, we would need to alter Pandas’ default display settings yet again.

# Rows x Columns

# Pandas reports how many rows and columns are in this dataset at the bottom of the output (9584 x 8 columns).

# This is very useful!

# This creates a Pandas DataFrame object — often abbreviated as df, e.g., bellevue_df. A DataFrame looks and acts a lot like a spreadsheet. But it has special powers and functions that we will discuss in the next few lessons.

# When reading in the CSV file, we also specified the encoding and delimiter. The delimiter specifies the character that separates or “delimits” the columns in our dataset. For CSV files, the delimiter will most often be a comma. (CSV is short for Comma Separated Values.) Sometimes, however, the delimiter of a CSV file might be a tab (\t) or, more rarely, another character.

# Display First n Rows
# To look at the first n rows in a DataFrame, we can use a method called .head().

print(bellevue_df.head(2))

print(bellevue_df.head(10))

# Display Random Sample
# To look at a random sample of rows, we can use the .sample() method.

print(bellevue_df.sample(10))

# Get Info
# To get important info about all the columns in the DataFrame, we can use .info().

# print(bellevue_df.info())
bellevue_df.info()

# his report will tell us how many non-null, or non-blank, values are in each column, as well as what type of data is in each column.

# Pandas Data Type             # Explanation

# object                       # string

# float64                      # float

# int64                        # integer

# datetime64                   # date time


# Calculate Summary Statistics
# To calculate summary statistics for every column in our DataFrame, we can use the .describe() method.

print(bellevue_df.describe())

# By default, .describe() will only compute columns with numerical data. To include all columns, we can use include='all.

# Pandas Review

# NaN is the Pandas value for any missing data. See “Working with missing data” for more information.

print(bellevue_df.describe(include='all'))

# Here are some insights that can be gleaned from these summary statistics:

# For the column date_in, the earliest recorded admission to the Bellevue Almshouse (first) is 1846-01-01 and the latest (last) is 1847-12-31

# For the column first_name, the most frequently occurring first name (top) is Mary, which appears 979 times (freq)

# For the column last_name, the most frequently occurring last name (top) is Kelly, which appears 137 times (freq)

# For the column age, average age in the dataset (mean) is 30, the youngest (min) is .8, and the oldest (max) is 97

# For the columns disease and profession, there are 75 unique (unique) diseases and 172 unique (unique) professions

# For the column children, there are 37 rows that include information about children (count) (i.e., rows that do not have blank values)


# Select Columns
# To select a column from the DataFrame, we will type the name of the DataFrame followed by square brackets and a column name in quotations marks.

print(bellevue_df['disease'])

column_disease = type(bellevue_df['disease'])
print(column_disease)  # <class 'pandas.core.series.Series'>

print(bellevue_df[['disease']])

print(type(bellevue_df[['first_name', 'last_name', 'disease']]))  # <class 'pandas.core.frame.DataFrame'>
print(bellevue_df[['first_name', 'last_name', 'disease']])

# See what happens if we try to select multiple columns as a Series…

# print(bellevue_df['first_name', 'last_name', 'disease'])


# Count Values
# To count the number of unique values in a column, we can use the .value_counts() method.
print(bellevue_df['disease'].value_counts())

# On Bellevue Almshouse “Diseases”

# Some were diagnosed with medically recognizable illnesses, including “fever,” “dropsy” and “neuralgia.” Others were diagnosed with “diseases” that made visible the ways in which immigrants were failing to meet the expectations of urban citizenship. These included “destitution” and “recent emigrant.” Neither of these diagnoses reflected an immigrant’s health. Nevertheless, they were treated as pathologies, and those pathologies governed city officials perceptions of immigrants. Sickness, injuries or destitution were subsumed under the pathology of “recent emigrant.” This diagnosis also determined immigrants’ paths through the New York City public health system.


# Look through the so-called “diseases” recorded in the Bellevue Almshouse data and consider what these categories reflect about New York City in the 1840s, particularly with regard to immigration status.

# To select the top 10 most frequent values in the “disease” column, we can combine value_counts() with regular Python list slicing.

print(bellevue_df['disease'].value_counts()[:10])
print(bellevue_df['profession'].value_counts()[:10])


# Make and Save Plots
# Pandas makes it easy to create plots and data visualizations. We can make a simple plot by adding .plot() to any DataFrame or Series object that has appropriate numeric data.

print(bellevue_df['disease'].value_counts()[:10].plot(kind='bar', title='Bellevue Almshouse:\nMost Frequent "Diseases"'))


# We specify the title with the title= parameter and the kind of plot by altering the kind= parameter:

# ‘bar’ or ‘barh’ for bar plots

# ‘hist’ for histogram

# ‘box’ for boxplot

# ‘kde’ or ‘density’ for density plots

# ‘area’ for area plots

# ‘scatter’ for scatter plots

# ‘hexbin’ for hexagonal bin plots

# ‘pie’ for pie plots

# For example, to make a horizontal bar chart, we can set kind='barh'

bellevue_df['disease'].value_counts()[:10].plot(kind='barh',title='Bellevue Almshouse:\nMost Frequent "Diseases"').get_figure().savefig('Bellevue')


# To make a pie chart, we can set kind='pie'

# bellevue_df['profession'].value_counts()[:10].plot(kind='pie', figsize=(10, 10), title='Bellevue Almshouse:\nMost Frequent "Professions"')


# To save a plot as an image file or PDF file, we can assign the plot to a variable called ax, short for axes.

# Then we can use ax.figure.savefig('FILE-NAME.png') or ax.figure.savefig('FILE-NAME.pdf').

# ax = bellevue_df['profession'].value_counts()[:10].plot(kind='pie', figsize=(10, 10), title='Bellevue Almshouse:\nMost Frequent "Professions"')
# ax.figure.savefig('Bellevue-professions_pie-chart.pdf')

# If your plot is being cut off in the image, see Pandas Basics Part 2 (“Prevent Labels From Getting Cut Off”).


# Filter/Subset Data
# We can filter a Pandas DataFrame to select only certain values. Filtering data by certain values is similar to selecting columns.

# We type the name of the DataFrame followed by square brackets and then, instead of inserting a column name, we insert a True/False condition. For example, to select only rows that contain the value “teacher,” we insert the condition bellevue_df['profession'] == 'teacher'

print(bellevue_df[bellevue_df['profession'] == 'teacher'])

# It can be helpful to isolate this condition and see that it produces a long list of True/False pairs for every row.

print(bellevue_df['profession'] == 'teacher')


# Filtering DataFrames can sometimes get confusing and unwieldy (as conditions within conditions pile up like Russian dolls). It can be helpful to make a separate variable for a filter, as below.

teacher_filter = bellevue_df['profession'] == 'teacher'
print(bellevue_df[teacher_filter])


# In a similar vein, it’s often useful to make a new variable for a filtered DataFrame. For example, let’s say we wanted to look at only the women in the dataset and see the most commons professions.

women_filter = bellevue_df['gender'] == 'w'
bellevue_women = bellevue_df[women_filter]
print(bellevue_women['profession'].value_counts())

# bellevue_women['profession'].value_counts().plot(kind='pie', figsize=(10,10), title='Bellevue Almshouse:\nMost Frequent "Professions" Among Women')


# There’s a lot we can do with filters beyond exact value matches with an equals operator ==.

# We can also incorporate >, <, >=, <= with integers, floats, and even dates. For example, we can filter the DataFrame for only people who arrived to the Bellevue Almshouse on or after ‘1847-04-17’

date_filter = bellevue_df['date_in'] >= '1847-04-17'
print(bellevue_df[date_filter])

# Write to CSV
# To output a new CSV file, we can use the .to_csv method with a name for the file in quotation marks.

# Here’s how we might output a new CSV file that only includes rows with women.

# bellevue_women.to_csv("Bellevue_women.csv", encoding='utf-8', index=False)
# In addition to a filename, we’re also specifying that the encoding is utf-8 and that the Index (the bolded left-most column) is not included in the CSV file.


# 5. Practise with your actual dataset
# Try these commands in JupyterLab:

# Command 1:
# df["age"].mean()



# Find the average age.

# Command 2:
# df["age"].median()



# Find the middle age.

# Command 3:
# df["age"].std()



# Find the standard deviation.

# Command 4:
# df["age"].value_counts()



# Find how frequently each age appears.

# Command 5:
# df["age"].isnull().sum()



# Count missing ages.