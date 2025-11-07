# -*- coding: utf-8 -*-
"""
Created on Tue Apr  1 11:50:17 2025

@author: lim sweet ann
"""

import numpy as np
import matplotlib.pyplot as plt

#Question A
#import data from file lab4_plot_data.txt
plot_data = np.genfromtxt("lab4_plot_data.txt", delimiter = "\t", dtype = float, encoding = "utf-8")

#extract x and y from data set
x = plot_data[0,:]
y = plot_data[1,:]


#Question B
plt.figure(figsize=(8, 6))

#plot for original x,y data
plt.plot(x,y, 'ro', label = "x")
plt.xlabel("x")
plt.ylabel("y")
plt.title("y against x")


#Question C
#create and plot function curve: y = sin(x) + 2
y2 = np.sin(x) + 2
plt.plot(x,y2, 'k-', label = "sin(x)+2")


#Question D
#Make another copy of y data instead of direct edit on original y data
y_copy = np.copy(y)

#find invalid data
neg_value = y < 0
y_nan = np.isnan(y_copy) 

#modify invalid data to valid data
neg_corrected = np.abs(y_copy[neg_value])
nan_corrected = y2[y_nan]


#Question E
#count for number of corrections made
count_neg_value = np.sum(neg_value)
count_nan = np.sum(y_nan)
print(f"{count_neg_value} negative values and {count_nan} NaN values have been corrected.")


#Question F
#plot invalid original data points in blue
plt.plot(x[neg_value],y[neg_value], 'bo', label = "Invalid data")
plt.plot(x[y_nan],y[y_nan], 'bo')

#plot corrected data points in green
plt.plot(x[neg_value],neg_corrected, 'go', label = "Corrected data")
plt.plot(x[y_nan],nan_corrected, 'go')

plt.legend(loc="lower left")



