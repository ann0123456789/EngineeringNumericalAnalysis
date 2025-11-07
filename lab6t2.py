# -*- coding: utf-8 -*-
"""
Created on Tue Apr 15 15:03:56 2025

@author: lim sweet ann
"""

import numpy as np

#import data from file numbers.txt
number_data = np.genfromtxt("numbers.txt", dtype = int, encoding = "utf-8")


#Question A
#find numbers end with 7 and divisible by 3
end_with7_div_by3 = 0
for i in range (len(number_data)):
    #check whether the number is divisible by 3
    if number_data[i] % 3 == 0:
        #check whether the number is end with 7
        if number_data[i] % 10 == 7:
            end_with7_div_by3 += 1
            
print(f"There are {end_with7_div_by3} numbers end in 7 and are divisible by 3")


#Question B
#find numbers end with 5 and divisible by 9
end_with5_div_by9 = 0
for j in range (len(number_data)):
    #check whether the number is divisible by 9
    if number_data[j] % 9 == 0:
        #check whether the number is end with 5
        if number_data[j] % 10 == 5:
            end_with5_div_by9 += 1
            
print(f"There are {end_with5_div_by9} numbers end in 5 and are divisible by 9")


#Question C
#find the maximum number 
max_end_with7_div_by3 = number_data[0]
counter1 = 0
for k in range (len(number_data)):
    if number_data[k] % 3 == 0:
        if number_data[k] % 10 == 7:
            #find maximum number
            if max_end_with7_div_by3 < number_data[k]:
                max_end_with7_div_by3 = number_data[k]
                counter1 = 1
            #count number of times it appears
            elif max_end_with7_div_by3 == number_data[k]:
                counter1 += 1
                
                
print(f"The largest integer that ends in 7 and is divisible by 3 is {max_end_with7_div_by3}, it appears {counter1} times.")

#Question D
max_end_with5_div_by9 = number_data[0]
counter2 = 0
for l in range (len(number_data)):
    if number_data[l] % 9 == 0:
        if number_data[l] % 10 == 5:
            #find maximum number
            if max_end_with5_div_by9 < number_data[l]:
                max_end_with5_div_by9 = number_data[l]
                counter2 = 1
            #count number of times it appears
            elif max_end_with5_div_by9 == number_data[l]:
                counter2 += 1

print(f"The largest integer that ends in 5 and is divisible by 9 is {max_end_with5_div_by9}, it appears {counter2} times.")


#Question E
print("\nLoops go through all elements in the array and use if statement to verify the element one by one, which might be slower when dealing with large dataset;"+
      "whereas boolean array and logical indexing provides a faster and efficient way for multiple criteria.")
print("\nFor example, the 'for loop' loops for every element within the array and check whether it meets the conditions;" + 
      "whereas boolean array and logical indexing filters data easily and use operations like sum() to count how many elements meet the criteria.")