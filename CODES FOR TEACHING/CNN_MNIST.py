#!/usr/bin/env python
# coding: utf-8

# In[1]:


from tensorflow import keras
import tensorflow as tf
from tensorflow.keras.datasets import mnist
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import *
import numpy as np


# In[2]:


(x_train, y_train), (x_test, y_test) = mnist.load_data()


# In[3]:


print(x_train.shape)
print(x_test.shape)
print(y_train.shape)
print(y_test.shape)


# In[4]:


img_rows, img_cols=28,28



# In[ ]:


import matplotlib.pyplot as plt
plt.imshow(x_train[3], cmap=plt.get_cmap('gray'))
plt.subplot(221)
plt.imshow(x_train[0], cmap=plt.get_cmap('gray'))
plt.subplot(222)
plt.imshow(x_train[1], cmap=plt.get_cmap('gray'))
plt.subplot(223)
plt.imshow(x_train[2], cmap=plt.get_cmap('gray'))
plt.subplot(224)
plt.imshow(x_train[3], cmap=plt.get_cmap('gray'))
# show the plot
plt.show()


# In[5]:


x_train = x_train.reshape(x_train.shape[0], img_rows, img_cols, 1)
x_test = x_test.reshape(x_test.shape[0], img_rows, img_cols, 1)
input_shape = (img_rows, img_cols, 1)


# In[ ]:


x_train.shape[0]


# In[6]:


x_train = x_train.astype('float32')
x_test = x_test.astype('float32')
x_train /= 255
x_test /= 255


# In[ ]:


x_train


# In[7]:


num_classes = 10
from tensorflow.keras.utils import to_categorical
y_train = to_categorical(y_train, num_classes)
y_test_copy=y_test
y_test = to_categorical(y_test, num_classes)


# In[ ]:


y_train[0]


# In[ ]:


a = x_train[0,:,:,0]


# In[ ]:


a.shape


# In[ ]:


print(y_test[1]); print(y_test_copy[1])


# In[8]:


model = Sequential()
model.add(Conv2D(32, kernel_size=(3, 3),
                 activation='relu',
                 input_shape=input_shape,padding="valid"))
model.add(Conv2D(64, (3, 3), activation='relu'))
model.add(MaxPooling2D(pool_size=(2, 2)))
model.add(Dropout(0.25))
model.add(Flatten())
model.add(Dense(128, activation='relu'))
model.add(Dropout(0.5))
model.add(Dense(num_classes, activation='softmax'))
model.compile(loss=keras.losses.categorical_crossentropy, metrics=['accuracy'])
model.summary()


# In[9]:


model.fit(x_train, y_train,
          batch_size=10,
          epochs=1,
          verbose=1,
          validation_data=(x_test, y_test))


# In[11]:


pre


# In[13]:


from sklearn.metrics import confusion_matrix
cm=confusion_matrix(y_test_copy,pre)
cm


# In[ ]:
