# -*- coding: utf-8 -*-
"""
Created on Tue Mar 25 16:01:11 2025

@author: lim sweet ann 34599576
"""

import numpy as np
import matplotlib.pyplot as plt

t = np.arange(0, 40.1, 0.5)

#Question A
def ave_vo2_max(t):
    """
    This function is used to calculate average VO2 max value of a rider 
       
    Args:
        t (float/array): Training time per week (hours)
           
    Returns:
        vo2Max (float/array): Predicted VO2 max value (mL/kg/min)
    """
       
    vo2Max = (0.1 * np.sin(0.065 * t) * (t**1.7)) + 31
    return vo2Max


#create array for data collected
rider = np.array(["Peter", "Steve", "Finn", "Helen", "Gary", "Sophie", "Lance Armstrong"])
time = np.array([5,9,12,17,26,32,38])
vo2 = ave_vo2_max(time)

#print predicted vo2max based on graph plotted
print(f"{rider[0]}'s average VO2 max is {vo2[0]:.3f}")
print(f"{rider[1]}'s average VO2 max is {vo2[1]:.3f}")
print(f"{rider[2]}'s average VO2 max is {vo2[2]:.3f}")
print(f"{rider[3]}'s average VO2 max is {vo2[3]:.3f}")
print(f"{rider[4]}'s average VO2 max is {vo2[4]:.3f}")
print(f"{rider[5]}'s average VO2 max is {vo2[5]:.3f}")
print(f"{rider[6]}'s average VO2 max is {vo2[6]:.3f}")


#plot for vo2max against t
plt.plot(t, ave_vo2_max(t), "b--")
plt.plot(time[0], vo2[0], "ko")
plt.plot(time[1], vo2[1], "ko")
plt.plot(time[2], vo2[2], "ko")
plt.plot(time[3], vo2[3], "ko")
plt.plot(time[4], vo2[4], "ko")
plt.plot(time[5], vo2[5], "ko")
plt.plot(time[6], vo2[6], "ko")


plt.legend(["VO2 Max", "Data collected"],loc="best")
plt.xlabel("Time (hour)")
plt.ylabel("VO2max value")
plt.title('Average VO2 Max Level')
plt.margins(0)
plt.show()







