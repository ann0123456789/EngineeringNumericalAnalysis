# -*- coding: utf-8 -*-
"""
Created on Tue Apr  1 11:19:32 2025

@author: lim sweet ann
"""

import numpy as np
import matplotlib.pyplot as plt

#Question A
#import data from file 'temperatures.txt'
temperature_data = np.genfromtxt("temperatures.txt", delimiter = ",", dtype = float, encoding = "utf-8")

#count for number of data points needed (number of days)
count_data = len(temperature_data)
time = np.arange(1,count_data+1)

plt.figure(figsize=(10, 8))


#Question B
#First subplot
plt.subplot(2,1,1)
plt.plot(time,temperature_data, "rd", label = "Raw Temperature Data")

plt.title("Raw Temperature Data against Time")
plt.xlabel("Time (day)")
plt.ylabel("Raw Temperature Data (°C)")
plt.xlim(0,count_data+1)
plt.legend(loc = "best")


#Question C
#Identify valid data within the range [0, 45]
valid_test = np.logical_and(temperature_data>=0, temperature_data<=45)

invalid_test_num = np.array([5,13,42])

#Set invalid data set as False to remove it from the plot
valid_test[invalid_test_num - 1] = False


#Question D
#Second subplot - valid temperature data only
plt.subplot(2,1,2)
plt.plot(time[valid_test],temperature_data[valid_test], "bo", label = "Valid Temperature Data")

plt.title("Valid Temperature Data against Time")
plt.xlabel("Time (Day)")
plt.ylabel("Valid Temperature Data (°C)")
plt.legend(loc = "best")
plt.xlim(0,count_data+1)

plt.tight_layout()
plt.show()
