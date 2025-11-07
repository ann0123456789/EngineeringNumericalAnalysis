# -*- coding: utf-8 -*-
"""
Created on Tue Apr  1 13:16:45 2025

@author: lim sweet ann
"""
import numpy as np

def remove_negatives(data1, data2):
    """The remove negatives function cleans provided data of negative numbers by removing them
        and provides information about the cleaning of this data
        Args:
            data1: vector of provided data to clean by removal of negative numbers
            data2: vector of provide data that corresponds to data1 (if data1 is the independent variables
            data2 would be the dependent variable, and vice versa)
        Returns:
            clean_data1: vector of provided data1 with negative numbers removed
            clean_data2: vector of provided data2 with elements that corresponds with negative numbers
            removed
            num_negative: The number of negative numbers in data1 (the number of removed elements)
            num_non_negative: The number of non-negative numbers in data1 (number of remaining elements)
    """
    
    neg_data = data1 < 0
    pos_data = data1 >= 0
    
    
    clean_data1 = data1[pos_data]
    clean_data2 = data2[pos_data]
    
    num_negative = np.sum(neg_data)
    num_non_negative = np.sum(pos_data)
    
    return clean_data1, clean_data2, num_negative, num_non_negative
    