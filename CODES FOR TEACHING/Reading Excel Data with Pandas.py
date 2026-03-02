import pandas as pd
data = pd.read_csv('D:\KL\ACSC & ML\ACSC\LAB\Hitesh\iris.csv')

data = pd.read_csv(r'D:\KL\ACSC & ML\ACSC\LAB\Hitesh\iris.csv')
data = pd.read_csv('D:\KL\ACSC & ML\ACSC\LAB\Hitesh/iris.csv')
data = pd.read_csv('D:\\KL\\ACSC & ML\\ACSC\\LAB\\Hitesh\\iris.csv')

data


data.describe()
#%% What is percentile?
#Percentiles are used in statistics to give you a number that describes 
#the value that a given percent of the values are lower than.

#Example: Let's say we have an array of the ages of all the people that lives in a street.

import numpy

ages = [5,31,43,48,50,41,7,11,15,39,80,82,32,2,8,6,25,36,27,61,31]

x = numpy.percentile(ages, 50)

print(x)
#%%
data.head()  # shows top n entries (default n = 5)

data.columns  # column names

data.iloc[2]  #accessing a particular row 


# Multirow selection
data.iloc[3:5]  
data.iloc[[3,45,6]]

data['petal_length'][149] #accessing a particular cell
data.loc[149,'petal_length']
data.iloc[149,2]

tmp_col = data['petal_length'] #backup 
tmp_col

#drop the column
print(data.head())
del data['petal_length']

print(data.head())


# Adding a column
data = data.join(tmp_col)
data.head()
# 2nd option
#data['new_col_name'] = tmp_col

# 3rd option
#data.insert(2, column='new_col_name', value=tmp_col)


data

#droping one row
data = data.drop(1)
data.shape

#Add one row
data.shape
data.loc[150] = [1,2,3,4,5]
data

#%%
# import the pandas library
import pandas as pd
# Dictionary of key pair values called data
data = {'Name':['Ashika', 'Tanu', 'Ashwin', 'Mohit', 'Sourabh'],
        'Age': [24, 23, 22, 19, 10]}
data
{'Age': [24, 23, 22, 19, 10],  'Name': ['Ashika', 'Tanu', 'Ashwin', 'Mohit', 'Sourabh']}
# Calling the pandas data frame method by passing the dictionary (data) as a parameter
df = pd.DataFrame(data)
df.shape
df.head()
#%%
# importing both pandas and numpy libraries
import pandas as pd
import numpy as np
# Dictionary of key pair values called data
data = {'name':['Tanu', np.nan],'age': [23, np.nan]}
df = pd.DataFrame(data)
df
#%%
# using the isnull() function
df.isnull()
#%%
df.fillna(0)
#%%