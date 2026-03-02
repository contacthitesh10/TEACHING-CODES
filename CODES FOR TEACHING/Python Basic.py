#%%

print ("Hello, Python!")

acc=99

print("acc=",acc1)
#%%
a=4

type(a)
#%%
#multiple assignment
a, b, c = 1, 2.0, "john" 

print(type(a)); print(type(b)); print(type(c))

del a

a

b=int(b)

type(b)
#%%
print('can do this', 5 , 'hello world')

name = "python"
age = 30
print ("My name is " + name + " and age is " + str(age)) #observe str
#%%
import keyword
print(keyword.kwlist)

and = 9
print(and) #observer keyword

# How to write Functions in python

def area(r,PI=3.14): 
    a=PI*r*r
    return a

Calculatecd_area = area(10)

print("The calculated area is =",Calculatecd_area)

#%%
import numpy
first_array=numpy.array([1,2,3])


first_array


print(type(first_array))
print(len(first_array))
print(first_array.shape)



import numpy as np
second_array=np.array([[1,2,3],[4,5,6]]) # observe the brackets
second_array
print(type(second_array))
print(len(second_array))
print(second_array.shape)
len(second_array[0]) + len(second_array[1])
print(second_array.shape[1])
second_array[0]
# list
first_list = [ 'abcd', 100 , 2.23, 'john', 70.2 ]

first_list


print(type(first_list))
print(len(first_list))
print(np.shape(first_list)) # observe the np.shape for list


print (first_list[0]) #
print (first_list[1:3]) 
print (first_list[2:])
print (first_list[-1])

#indexing
first_list.index(2.23)
combine_list=[[1,2,3],[4,5,6]]
combine_list[1]
np.shape(combine_list[0][1])
np.shape(combine_list[0])
len(combine_list[0])+len(combine_list[1])
combine_list[1].index(4)
#%%
tinylist = [123, 'john']
print (tinylist * 3) #guess the output
print (first_list + tinylist)


first_list.append(1)


first_list


first_list.append(tinylist[0])
first_list

multiple_list=[[]]
multiple_list1=[[[]]]
multiple_list2=[[],[],[]]



#shuffling the list
list_values=[0,1,2,3,4,5]
list_labels=[0,1,0,1,0,1]
from sklearn.utils import shuffle
x,y = shuffle(list_values,list_labels, random_state=1)
p,q = shuffle(list_values,list_labels,random_state=42)

# dictionary. works on key and values

first_dict = {}
first_dict['one'] = "This is one"
first_dict[2]= "This is two"

print(type(first_dict)) 
print (first_dict['one']) # Prints value for 'one' key
print (first_dict[2]) # Prints value for 2 key


tinydict = {'name': 'john','id_code':6734, 'dept': 'sales'}
print (tinydict) # Prints complete dictionary
print (tinydict.keys()) # Prints all the keys
print (tinydict.values()) # Prints all the values


#  if alse statement

a = 21
b = 10

if ( a == b ):
    print (" a is equal to b")
else:
    print (" a is not equal to b")  


# Students need to tell output of the following instruction
a+=1


# Python Comparison Operators

data=[1,2,3,4,5,6,11,12,13]
data1=[1,2,3,7,8,9,15,16,17]
compare = (np.array(data) == np.array(data1))
compare

#%%
import numpy as np
a = np.array(data)
#%%
compare_list=list(compare)


# membership functions
a = 10
b = 20
list = [1, 2, 3, 4, 5 ]
if ( a in list ):
    print (" a is available in the given list")
else:
    print (" a is not available in the given list")


# Students need to write similar above mentioned code for b

import numpy as np
a=np.ones((3,3))

a

a1 = a.tolist() #array to list
a2 = np.array(a1)
a2

num = -9
if num > 0:
    print("Positive number")
elif num == 0:
    print("Zero")
else:
    print("Negative number")
    

# A small code to test which of three number is the greatest
a=1
b=2
c=3
if(a>b):
  if(a>c):
    print ('%d is the greatest' %a)
  else:
    print ('%d is greatest' %c)
else:
  if(b>c):
    print ('%d is the biggest' %b)
  else: 
    print ('%d is greatest' %c)
    
# Taking inputs from user and using functions for modular code...

a = input("Enter your value: ") 
print(a)
b = input("Enter your value: ") 
print(b) 
c = input("Enter your value: ") 
print(c) 

def maximum(a,b,c):
  if(a>b):
    if(a>c):
      return a
    else:
      return c
  else:
    if(b>c):
      return b
    else: 
      return c

max = maximum(a,b,c)
print("Maximum is", max)

a = np.array([[1,2,3,4,5],[6,7,8,9,10],[11,12,13,14,15]])
print(a)
print(len(a))
print(a.shape)
print(len(a[0])+len(a[1])+len(a[2]))

b = a.shape
print(b[0]*b[1])
print("The shape of the array is ",a.shape[0] * a.shape[1])

c = [[1,2,3,4],[5,6,7,8],[9,10,11,12]]
print("The shape of the list c is ",np.shape(c)[0]*np.shape(c)[1])

#%% plotting

import matplotlib.pyplot as plt

fold=[0,1,2,3,4]
acc=[90,91,92,93,94]

for x1,y1 in zip(fold,acc):
    plt.text(x1, y1, '%.2f' % y1, ha='right', va= 'top', color='blue')
plt.plot(acc)
plt.title('train accuracy')
plt.ylabel('accuracy')
plt.xlabel('fold')
plt.legend(['train'])
#%%

import matplotlib.image as mpimg
img=mpimg.imread('C:\\Users\\Hitesh\\Desktop\\sachin.jpg')
imgplot = plt.imshow(img)
#%%
import numpy as np
np_array = np.random.random((5,2))
print(np_array)
#%%
#%%
import numpy as np
random.seed(5)
np_array = np.random.random((5,2))

print(np_array)
random.seed(5)
#%%
#%%
import cv2

img = cv2.imread('C:\\Users\\Hitesh\\Desktop\\sachin.jpg')
#imgr = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)
#cv2.imshow("sachin", imgr)


gray_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
cv2.imshow("sachin grayScale", gray_image)
k = cv2.waitKey(0)
#%%
print("enter the number")
n=int(input())
fact = n
for i in range(1,n):
    fact = fact*i
print(fact)

#%%
#%%
userlist = list(map(int,input().split()))
print(max(userlist))

#%%
userlist = list(map(int,input().split()))
max = userlist[0]
for i in range(1,len(userlist)):
    if(max<userlist[i]):
        max = userlist[i]
print(max)




















