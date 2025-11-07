# -*- coding: utf-8 -*-
"""
Created on Tue Apr  8 17:40:27 2025

@author: lim sweet ann
"""

import numpy as np
import matplotlib.pyplot as plt
import eng1014 as eng
import numpy.polynomial.polynomial as nppoly

#Question A
# Import the text file 
data = np.genfromtxt("experimental_dNdt.txt", delimiter = "\t", dtype = float, encoding = "utf-8", skip_header = 6, skip_footer = 11)

#extract data 
time = data[:,0]
dN_dt = data[:,1]

#plotting original data
plt.figure(figsize=(8,6))
plt.plot(time, dN_dt, 'k-', label = "Raw data")
plt.xlabel("Time (days)")
plt.ylabel("dN/dt")
plt.title("Time evolution of the rate of bacteria formation")


#Question B
#first section looks like a linear line
#estimating and cutting first section
time_section1 = time[:110]
dN_dt_section1 = dN_dt[:110]
#plt.plot(time_section1, dN_dt_section1, 'k-', label = "Section 1")

#linear coefficient
a0_sec1, a1_sec1, r2_sec1 = eng.linreg(time_section1, dN_dt_section1)
sec1_func = lambda time_section1: a0_sec1 + a1_sec1*time_section1

# plot the fitted linear line
time_section1_vec = np.linspace(time_section1[0], time_section1[-1])
plt.plot(time_section1_vec, sec1_func(time_section1_vec), "r", label = f"dN/dt = {a0_sec1:.2f} + {a1_sec1:.2f}*time", linewidth = 2)


#second section looks like a polynomial curve
#estimating and cutting second section
time_section2 = time[110:210]
dN_dt_section2 = dN_dt[110:210]
#plt.plot(time_section2, dN_dt_section2, 'k-', label = "Section 2")

#plotting parabolic curve using polynomial model
sec2_func = nppoly.polyfit(time_section2, dN_dt_section2, 2)
time_section2_vec = np.linspace(time_section2[0], time_section2[-1])

plt.plot(time_section2_vec, nppoly.polyval(time_section2_vec, sec2_func), "b", label = f"dN/dt = {sec2_func[2]:.2f} * time^2 + {sec2_func[1]:.2f} * time + {sec2_func[0]:.2f}", linewidth = 2)


#third section looks like a linear line
#estimating and cutting third section
time_section3 = time[210:]
dN_dt_section3 = dN_dt[210:]
#plt.plot(time_section3, dN_dt_section3, 'k-', label = "Section 3")

#linear coefficient
a0_sec3, a1_sec3, r2_sec3 = eng.linreg(time_section3, dN_dt_section3)
sec3_func = lambda time_section3: a0_sec3 + a1_sec3*time_section3

# plot the fitted linear line
time_section3_vec = np.linspace(time_section3[0], time_section3[-1])

plt.plot(time_section3_vec, sec3_func(time_section3_vec), "g", label = f"dN/dt = {a0_sec3:.2f} + {a1_sec3:.2f}*time", linewidth = 2)

plt.legend(loc="best")