# -*- coding: utf-8 -*-
"""
Created on Tue Mar 25 16:32:43 2025

@author: lim sweet ann 34599576
"""

import numpy as np

def cal_l_and_perimeter(W,A):
    """
    This function is used to calculate the length (L) and perimeter of a fence 
       
    Args:
           W (float): Width of rectangle (meters)
           A (float): Total enclosed area (square meters)
           
    Returns:
          L: Length of Rectangle (meters)
          perimeter: Perimeter of the fence (meters)
       """
       
    len_of_triangle = (W/2)
    D = np.sqrt((len_of_triangle**2) + (len_of_triangle**2))
    
    L = (A - (2 * 1/2 * len_of_triangle *len_of_triangle)) / W
    perimeter = D + D + W + L + L    
    
    return np.round(L,2), np.round(perimeter,2)

