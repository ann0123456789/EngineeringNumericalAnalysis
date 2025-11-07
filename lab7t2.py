# -*- coding: utf-8 -*-
"""
Created on Tue Apr 29 15:04:22 2025

@author: lim sweet ann
"""

import numpy as np
import matplotlib.pyplot as plt

#initialize variable used
T = 1
wave = np.arange(-T, T, 0.001)
f = np.zeros(np.size(wave))


def f_func(wave):
    """
    This function used to define the square wave function
    
    Args:
        wave (float): a single t value
           
    Returns:
        +1 for 0 <= t < T
        -1 for -T <= t < 0
        NaN if value is outside range [-T, T] 
    
    """
    if 0 <= wave <= T:
        return 1
    elif -T <= wave < 0:
        return -1
    else:
        return np.nan
    
    
def partial_sum(n):
    """
    This function calculate partial sum of Fourier series up to n terms
    
    Args:
        n (int): number of terms in the partial sum
        
    Returns:
        the partial sum of the Fourier series up to N terms
    
    """
    sum_F = 0
    for k in range (n+1):
        sum_F += 1/(2*k + 1) * np.sin((2*k+1)*np.pi*wave/T)
    return 4/np.pi * sum_F


#get original square wave function f(t) 
for i in range(len(wave)):
    f[i] = f_func(wave[i])
    
    
#get partial sum for different N    
n1 = partial_sum(1)
n3 = partial_sum(3)
n5 = partial_sum(5)
n7 = partial_sum(7)
n9 = partial_sum(9)    
    
    
#plot graph
plt.figure(figsize = (7,4))
plt.plot(wave, f, label = "f(t) Square Wave")
plt.plot(wave,n1, label = "N=1")
plt.plot(wave,n3, label = "N=3")
plt.plot(wave,n5, label = "N=5")
plt.plot(wave,n7, label = "N=7")
plt.plot(wave,n9, label = "N=9")

plt.xlabel("t")
plt.ylabel("f(t)")
plt.legend(loc = "best")
plt.title("Partial Sum of the Fourier Series in the Square Wave")
plt.show()