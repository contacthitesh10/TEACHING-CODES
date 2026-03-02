import keras
from keras.utils import np_utils
import os, cv2
import numpy as np
from sklearn.utils import shuffle
from sklearn.model_selection import train_test_split
from tensorflow import keras
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import *
import tensorflow
from tensorflow.keras.utils import to_categorical

#%%
Folder_Path_DogCat = r"D:\KL\Skilling\Dataset\Dog-Cat Limited/"

Folder_list_DogCat = os.listdir(Folder_Path_DogCat)

Folder_list_DogCat

#%%

img_path_Dog = r"D:\KL\Skilling\Dataset\Dog-Cat Limited/Dog/"

img_list_Dog = os.listdir(img_path_Dog)

img_list_Dog

#%%

img_Dog_list=[]

for img in img_list_Dog:
  input_img = cv2.imread(img_path_Dog + img,0)
  input_img = cv2.resize(input_img,(128,128))
  img_Dog_list.append(input_img)

np.shape(img_Dog_list)

#%%
img_Dog_array = np.array(img_Dog_list)
img_Dog_array = img_Dog_array.astype('float32')
img_Dog_array /= 255

img_Dog_array.shape

#%%
img_path_Cat = r"D:\KL\Skilling\Dataset\Dog-Cat Limited/Cat/"

img_list_Cat = os.listdir(img_path_Cat)

img_Cat_list=[]

for img in img_list_Cat:
  input_img = cv2.imread(img_path_Cat + img,0)
  input_img = cv2.resize(input_img,(128,128))
  img_Cat_list.append(input_img)

img_Cat_array = np.array(img_Cat_list)
img_Cat_array = img_Cat_array.astype('float32')
img_Cat_array /= 255

#%%
x = np.vstack((img_Dog_array, img_Cat_array))
print(x.shape)
x = np.expand_dims(x,axis=3)
x.shape
#%%
img_Dog_array.shape
#%%
num_of_samples = img_Dog_array.shape[0] + img_Cat_array.shape[0]
y = np.ones((num_of_samples,),dtype='int64')

y[len(img_Dog_array):]=0

x, y = shuffle(x, y, random_state=2)

x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)

y_train = to_categorical(y_train, 2)
y_test_org = y_test
y_test = to_categorical(y_test, 2)

img_rows, img_cols = len(x_train[0]), len(x_train[0])
input_shape = (img_rows, img_cols, 1)


#%%
y_train.shape


#%%

np.save(r'D:\KL\Skilling\Dataset\Dog-Cat Limited/y_train', y_train)
np.save(r'D:\KL\Skilling\Dataset\Dog-Cat Limited/x_train', x_train)
np.save(r'D:\KL\Skilling\Dataset\Dog-Cat Limited/y_test', y_test)
np.save(r'D:\KL\Skilling\Dataset\Dog-Cat Limited/x_test', x_test)
np.save(r'D:\KL\Skilling\Dataset\Dog-Cat Limited/y_test_org', y_test_org)

#%%
from sklearn.model_selection import KFold

train_index1=[];test_index1=[]
kf = KFold(n_splits=10,shuffle=True)
kf.get_n_splits()
i1 = 0

for train_index, test_index in kf.split(x,y): # x is images and y is labels
    train_index1.append(train_index); test_index1.append(test_index)
    X_train, X_test = x[train_index], x[test_index]
    Y_train, Y_test = y[train_index], y[test_index]
#%%
import numpy as np
x_train = np.load('/content/drive/MyDrive/Aswini Sir/x_train.npy')
#%%