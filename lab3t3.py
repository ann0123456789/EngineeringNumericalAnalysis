# -*- coding: utf-8 -*-
"""
Created on Tue Mar 25 15:28:34 2025

@author: lim sweet ann 34599576
"""

import numpy as np
import matplotlib.pyplot as plt

#initialize number of days and frequency
t = np.arange(1,366)
freq = (2 * np.pi)/365

def average_daily_temperature(Tpeak, tpeak, Tmean):
    """
    This function is used to calculate daily temperatures with annual variation 
       
    Args:
        Tpeak (float): highest daily mean temperature
        tpeak (int): the day that the peak temperature occurs
        Tmean (float): mean temperature over a year
           
    Returns:
        temp: temperature for every day of the year as a 365-element vector   
        minTemp: minimum temperature for the year
        minTempDay: the day with the minimum temperature  
        
    """
    temp = Tmean + (Tpeak - Tmean)*(np.cos(freq * (t-tpeak))) 
    min_temp = np.min(temp)
    min_temp_index = np.argmin(temp)
    min_temp_day = t[min_temp_index]
    return temp, min_temp, min_temp_day


#temperature for melbourne
melbourne = average_daily_temperature(25.9, 13, 19.8) 
print(f"Minimum temperature in Melbourne is {melbourne[1]:.2f}°C on the {melbourne[2]} day")

#temperature for newyork
new_york = average_daily_temperature(24.8, 185, 12.6)
print(f"Minimum temperature in New York is {new_york[1]:.2f}°C on the {new_york[2]} day")


#plot for melbourne
plt.plot(t, melbourne[0], "k-", label = "Melbourne")
plt.plot(melbourne[2], melbourne[1], "r*", label = "Minimum Temperature in Melbourne")

#plot for newyork
plt.plot(t, new_york[0], "k--", label = "New York")
plt.plot(new_york[2], new_york[1], "b*", label = "Minimum Temperature in New York")


plt.legend(loc="upper left", bbox_to_anchor=(1,1))
plt.xlabel("Day")
plt.ylabel("Temperature (°C)")
plt.xlim(0,365)
plt.title('Average Daily Temperature')

plt.show()