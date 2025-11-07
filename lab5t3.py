# -*- coding: utf-8 -*-
"""
Created on Tue Apr  8 15:59:34 2025

@author: lim sweet ann
"""

import numpy as np
import matplotlib.pyplot as plt
import eng1014 as eng

#initializing data
mass = np.array([478, 81, 60, 3, 0.26, 0.034])
metabolism = np.array([273,76,53,4.9,1.42,0.81])

#Question A
#plotting original data
plt.plot(mass, metabolism, 'rd', label = "Raw Data")
plt.xlabel("Mass (kg)")
plt.ylabel("Metabolism (Watts)")


#Question B
#linear fitting based on power law model
mass_lin = np.log10(mass)
metabolism_lin = np.log10(metabolism)  

#non-linear coefficients of the power model fit
a0, a1, r2 = eng.linreg(mass_lin, metabolism_lin)

alpha = 10**a0
beta = a1

plt.title(f"$metabolism = {alpha:.2f}mass^{{{beta:.2f}}}$")


#Question C
#plotting power law model
alpha_power = 10**a0
beta_power = a1

metabolism_lin_scale = lambda mass: alpha_power * mass**beta_power
mass_array = np.arange(0,500)

plt.plot(mass_array, metabolism_lin_scale(mass_array), "b-", label=f"$metabolism = {alpha:.2f}mass^{{{beta:.2f}}}$")


#Question D
#interpolate the metabolic rate of tiger
interpolate_mass = 235
interpolate_metabolism = metabolism_lin_scale(interpolate_mass)
interpolate_label = f"Tiger: {interpolate_mass:.2f}kg, {interpolate_metabolism:.2f}Watts"
plt.plot(interpolate_mass, interpolate_metabolism, 'kd', label = interpolate_label)

plt.legend(loc = "best")