# -*- coding: utf-8 -*-
"""
Created on Tue Apr 29 15:47:50 2025

@author: lim sweet ann
"""

import numpy as np

#initialize variables 
n_max = 40
alpha = np.arange(5, 21)
beta = np.arange(10, 31)

p=0
p_min = float('inf')

#calculate growth of pollutant
for j in alpha:
    for k in beta:
        total = 0
        for i in range (1, n_max+1):
            total += (k)/(i**2) + np.absolute(np.sin(j))
        p = 1/100 * total
        
        #check for minimum p value
        if p < p_min:
            p_min = p
            alpha_min = j
            beta_min = k
            
            
#print console 
print(f"Smallest p value: {p_min}")
print(f"Corresponding alpha value: {alpha_min}")
print(f"Corresponding beta value: {beta_min}")