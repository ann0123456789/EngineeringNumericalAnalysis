# -*- coding: utf-8 -*-
"""
Created on Tue Apr 29 16:15:16 2025

@author: lim sweet ann
"""

import numpy as np
import matplotlib.pyplot as plt

#initialize variables
x_cust = np.array([3,4,7,21,14,28])
y_cust = np.array([25,15,18,3,23,4])
volume = np.array([3,4,2,5,8,3])

#grid from 0 - 30 km
x_centre = np.arange(0, 31)
y_centre = np.arange(0, 31)

min_cost = float('inf')

#calculate delivery cost    
for x in x_centre:
    for y in y_centre:
        total = 0
        for cus in range (len(x_cust)):
            #distance on straight line distance
            cus_dis = np.sqrt((x-x_cust[cus])**2 + (y-y_cust[cus])**2)
            total += 0.5 * cus_dis * volume[cus]
        #check for minimum cost
        if total < min_cost:
            min_cost = total
            best_x = x
            best_y = y
            
print(f"Minimum cost: ${min_cost:.2f}")
print(f"Location of distribution centre: ({best_x}km, {best_y}km)")

#plot location of customers and distribution centre
plt.plot(x_cust, y_cust, 'ko', label = "Customers")
plt.plot(best_x, best_y, 'rd', label = f"Distribution centre at ({best_x}, {best_y})")
plt.title("Location of Customers and Distribution Centre")
plt.xlim(0, 30)
plt.ylim(0,30)
plt.xlabel("x (kilometres)")
plt.ylabel("y (kilometres)")
plt.legend(loc = "best")
plt.show()