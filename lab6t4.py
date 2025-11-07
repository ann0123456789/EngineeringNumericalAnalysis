# -*- coding: utf-8 -*-
"""
Created on Tue Apr 15 16:04:44 2025

@author: lim sweet ann
"""

import numpy as np
import matplotlib.pyplot as plt

#initialize variables needed as list
house = [1370000]
saved = [house[0] * 0.12]
deposit = [house[0] * 0.2]

income = 115000
year = [2024]

#loop until his saving is enough for paying deposit of house (until saving > deposit)
while saved[-1] < deposit[-1]:
    #current year saving
    saving_from_income = income * 0.34
    new_saved = saved[-1] + saving_from_income
    saved.append(new_saved)

    income *= 1.09
    
    #current house price
    house_increase = house[-1] * 0.11
    new_house = house[-1] + house_increase
    house.append(new_house)
    
    #current deposit amount
    new_deposit = new_house * 0.2 
    deposit.append(new_deposit)
    
    #current year
    new_year = year[-1] + 1
    year.append(new_year)

#set year, savings and deposit prices in array type
year_array = np.array(year)
deposit_array = np.array(deposit)
saved_array = np.array(saved)

#plotting data
plt.plot(year_array, deposit_array, 'r',label = "Deposit")
plt.plot(year_array, saved_array, 'b', label = "Saving")

plt.xlabel("Year")
plt.ylabel("Amount ($)")
plt.title(f"Mr. ENG1014 saves enough for deposit in {year[-1]-year[0]} years")


plt.legend(loc = "best")
plt.tight_layout()
plt.show()