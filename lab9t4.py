# -*- coding: utf-8 -*-
"""
Created on Tue May 13 15:16:15 2025

@author: lim sweet ann
"""

import numpy as np
import eng1014 as eng

#initialize variable needed
H = 26

#define function given
f = lambda z: 12 * (z**2 / (4 + z**2)) * np.exp(-3*z/H)
rotational_moment = lambda z: z * f(z)

# get gold standart for total rotational moment
z = np.linspace(0, H, 1001)
rotational_moment_z = rotational_moment(z)
gold_standard = eng.comp_simp13_vector(z, rotational_moment_z)

print(f"Gold standard rotational moment: {gold_standard:.6f}")


#error function
error = lambda I_estimated : np.abs(I_estimated - gold_standard) * (gold_standard ** -1) * 100

target = 0.1
error_trap = 100

n_trap = 1

#get minimum num of points needed for composite trapezoidal rule
while error_trap > target:
    n_trap += 1
    z = np.linspace(0, H, n_trap)
    I_estimated_trap = eng.comp_trap(rotational_moment, 0, H, n_trap)
    error_trap = error(I_estimated_trap)
    
    
print(f"\nMinimum number of segments required for composite trapezoidal rule to achieve a percentage error of 0.1% is {n_trap-1}")

#get minimum num of points needed for composite simpsons 1/3 rule
error_13 = 100
n_simp = 1
while error_13 > target:
    n_simp += 2
    z = np.linspace(0, H, n_simp)
    I_estimated_13 = eng.comp_simp13(rotational_moment, 0, H, n_simp)
    error_13 = error(I_estimated_13)
    
    
print(f"\nMinimum number of segments required for Simpson's 1/3 rule to achieve a percentage error of 0.1% is {n_simp-1}")
