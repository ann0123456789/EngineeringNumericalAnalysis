# -*- coding: utf-8 -*-
"""
Created on Tue Apr  8 15:00:30 2025

@author: lim sweet ann
"""

import numpy as np
import matplotlib.pyplot as plt
import eng1014 as eng


#Question A
# Import the text file 
bubble = np.genfromtxt("bubbles.txt", delimiter = "\t", dtype = float, encoding = "utf-8", skip_header = 1)

#extract data
photo_num = bubble[:,0]
hour = bubble[:,1]
num_added = bubble[:,2]
cumulative = bubble[:,3]

#plotting original data
plt.plot(hour, cumulative, 'ro', label = "Raw data")
plt.xlabel("Hours elapsed (hour)")
plt.ylabel("Cumulative number of bubbles")
plt.title("Cumulative Bubble Count versus Hours Elapsed")


#Question B
#Linear fitting based on saturation-growth model
#as the first data is 0, removing the first data to avoid division by 0
hour_lin = 1/hour[1:]
cumulative_lin = 1/cumulative[1:]

a0, a1, r2 = eng.linreg(hour_lin, cumulative_lin)

#Saturation-growth model fitting
alpha = 1/a0
beta = a1*alpha

print(f"Model of cumulative bubbles: # bubbles = {alpha:.3f}* hours/(hours + {beta:.3f})")


#Question C
#plotting saturation-growth model
y_func = lambda hour: alpha*hour / (beta + hour)
hour_array = np.arange(hour[0], hour[-1]+0.1, 1e-4)
plt.plot(hour_array, y_func(hour_array), "b", label = f"$y = {alpha:.3f}*hour / ({beta:.3f} + hour)$")
plt.legend(loc = "best")

plt.tight_layout()
plt.show()

#Question D
print("\nAs time increases, the champagne will eventually stop to produce bubbles, " +
      "which will be approched to a maximum, makes it fits with saturation-growth model.")
print("In contrast, a power-growth model will keep increasing indefinitely, which makes it not realistic in this scenario.")
