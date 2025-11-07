# -*- coding: utf-8 -*-
"""
Created on Tue Apr 29 17:17:15 2025

@author: lim sweet ann
"""
import numpy as np

def prime_factors(n,p):
    """
    This function used to find the nth number divisible by p unique prime factors
    
    Args:
        n (int): the nth value
        p (int): number of unique prime factors
            
    Returns:
        current_number (int): the nth number
        unique_factors (array): unique prime factors of the number
        
    """
    #check for valid input paramaters 
    if round(n) != n or round(p) != p:
        raise ValueError("Error! Input is not an integer")
    if p <= 1:
        raise ValueError("Error! p must be greater than 1")
    
    count = 0
    current_number = 1
    
    while count < n:
        current_number += 1
        divisor = 2
        factors = []
        unique_factors = []
        num = current_number
        
        while divisor <= num:
            while num % divisor == 0:
                factors.append(divisor)
                num = num // divisor
            divisor += 1
            
        if num > 1:
            factors.append(num)
        
        #remove duplicated factors
        factors_array = np.array(factors)
        unique_factors = np.unique(factors_array)
        
        if len(unique_factors) == p:
            count += 1
        
    return current_number, unique_factors
        
#find particular numbers' factors        
num1, factors1 = prime_factors(15,2)
num2, factors2 = prime_factors(10,4)
num3, factors3 = prime_factors(10,3)

print(f"The 15th number divisible by 2 unique prime factors is {num1} with the factors ", end='')
#print each factor one by one
for k in range(len(factors1)):
    if k == len(factors1)-1:
        print(factors1[k])
    else:
        print(factors1[k], end=", ")

print(f"The 10th number divisible by 4 unique prime factors is {num2} with the factors ", end='')
#print each factor one by one
for l in range(len(factors2)):
    if l == len(factors2)-1:
        print(factors2[l])
    else:
        print(factors2[l], end=", ")

print(f"The 10th number divisible by 3 unique prime factors is {num3} with the factors ", end='')
#print each factor one by one
for m in range(len(factors3)):
    if m == len(factors3)-1:
        print(factors3[m])
    else:
        print(factors3[m], end=", ")