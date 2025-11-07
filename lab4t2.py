# -*- coding: utf-8 -*-
"""
Created on Tue Apr  1 10:44:20 2025

@author: lim sweet ann
"""

import numpy as np

#import data from file numbers.txt
number_data = np.genfromtxt("numbers.txt", dtype = int, encoding = "utf-8")


#Question A
#find numbers end with 7 and divisible by 3
end_with7_div_by3 = np.logical_and(number_data%3 == 0, number_data%10 == 7)


count_end_with7_div_by3 = np.sum(end_with7_div_by3)
print(f"There are {count_end_with7_div_by3} numbers end in 7 and are divisible by 3")


#Question B
#find numbers end with 5 and divisible by 9

end_with5_div_by9 = np.logical_and(number_data%9 == 0, number_data%10 == 5)

count_end_with5_div_by9 = np.sum(end_with5_div_by9)
print(f"There are {count_end_with5_div_by9} numbers end in 5 and are divisible by 9")


#Checking / Alternative way:
#result = number_data[end_with5_div_by9]
#counter = len(result)
#print(counter)


#Question C
#find the maximum number 
max_end_with7_div_by3 = np.max(number_data[end_with7_div_by3])
#count how many time it appears in the whole data set
counter1 = np.sum(number_data == max_end_with7_div_by3)
print(f"The largest integer that ends in 7 and is divisible by 3 is {max_end_with7_div_by3}, it appears {counter1} times.")


#Question D
max_end_with5_div_by9 = np.max(number_data[end_with5_div_by9])
counter2 = np.sum(number_data == max_end_with5_div_by9)
print(f"The largest integer that ends in 5 and is divisible by 9 is {max_end_with5_div_by9}, it appears {counter2} times.")