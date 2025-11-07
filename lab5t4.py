# -*- coding: utf-8 -*-
"""
Created on Tue Apr  8 16:39:52 2025

@author: lim sweet ann
"""

import numpy as np
import matplotlib.pyplot as plt
import eng1014 as eng
import numpy.polynomial.polynomial as nppoly


#Question A
# Import the text file 
cockroach = np.genfromtxt("cockroach_population.csv", delimiter = ",", dtype = float, encoding = "utf-8", skip_header = 1)

time = cockroach[:,0]
number = cockroach[:,1]

#plotting original data
plt.figure(figsize=(8,6))
plt.plot(time, number, 'ro', ms = 3, label = "Raw data")
plt.xlabel("Time (days)")
plt.ylabel("Number of Cockroaches")
plt.title("Rate of Increase in the Number of Cockroaches")


#Question B
#plotting parabolic curve using polynomial model
parabola = nppoly.polyfit(time, number, 2)
time_array = np.linspace(min(time), max(time))
label_parabola = f"Number of Cockroaches = ${parabola[2]:.4f} * time^{2} + {parabola[1]:.4f} * time + {parabola[0]:.4f}$"

plt.plot(time_array, nppoly.polyval(time_array, parabola), 'k-', label = label_parabola, linewidth = 3)


#Question C
#Linear fitting based on exponential law model
number_lin = np.log(number)  
a0, a1, r2 = eng.linreg(time, number_lin)

#plotting exponential law model
alpha = np.exp(a0)
beta = a1
number_exp = lambda time: alpha * np.exp(beta*time)

label_exp = f"Number of Cockroaches = ${alpha:.4f}e^{{{beta:.4f} * time}}$"
plt.plot(time_array, number_exp(time_array), "b-", label= label_exp, linewidth = 3)

plt.legend()


#Question D
print("Parabolic curve has a minimum point, which predicts an unrealistic population decrease and contradicts with the observed cockroach growth patterns. ")
print("\nIn contrast, an exponential curve increase exponentially, which is suitable to represent the continuous population growth of cockroaches.")
