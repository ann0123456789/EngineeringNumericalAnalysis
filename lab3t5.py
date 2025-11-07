# -*- coding: utf-8 -*-
"""
Created on Tue Mar 25 16:28:25 2025

@author: lim sweet ann 34599576
"""
import numpy as np
import matplotlib.pyplot as plt
import lab3t5_module as lab

W = np.arange(4,15.001,0.01)
A = 102
fence = lab.cal_l_and_perimeter(W, A)

#find the minimum perimeter with its corresponding width
min_perimeter = np.min(fence[1])
min_perimeter_index = np.argmin(fence[1])
min_w = W[min_perimeter_index]

print(f"The minimum perimeter is {min_perimeter:.2f}m with width {min_w:.2f}m")


#plot for perimeter against width
plt.plot(W,fence[1], "k-", label = "Perimeter")
plt.plot(min_w,min_perimeter, 'bd', label = "Minimum perimeter")

plt.title("Perimeter Against Width of Fence")
plt.xlabel("Width (m)")
plt.ylabel("Perimeter (m)")
plt.legend(loc = "best")
