# -*- coding: utf-8 -*-
"""
Created on Tue Mar 25 15:00:49 2025

@author: lim sweet ann 34599576
"""

import numpy as np

#Question A
convert_fahrenheit_to_celsius = lambda fahrenheit:5/9 * (fahrenheit - 32)
print(f"86°F equals to {convert_fahrenheit_to_celsius(86):.1f}°C")


#Question B
hypotenuse = lambda a,b : np.sqrt((a**2) + (b**2))
print(f"With two shorter ends, where a=3 and b=4, the hypotenuse of triangle is {hypotenuse(3,4)}")


#Question C
spaced_vector = lambda start, end, resolution : np.linspace(start, end, int((end - start) / resolution) + 1)
result = spaced_vector(5,10,0.2)
#print(result)
print(f"The numbers in indices 3 is {result[3]}")
print(f"The numbers in indices 11 is {result[11]}")
print(f"The numbers in indices 20 is {result[20]}")


#Question D
convert_feet_to_metres = lambda feet : 0.3048 * feet
print(f"5ft equals to {convert_feet_to_metres(5):.3f} metres")