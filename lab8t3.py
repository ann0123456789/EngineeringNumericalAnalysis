# -*- coding: utf-8 -*-
"""
Created on Tue May  6 13:53:47 2025

@author: lim sweet ann
"""

import numpy as np
import eng1014 as eng
import matplotlib.pyplot as plt

#initialize variables needed
pc_start = 122000
pc_end = 77000
ps_start = 12000
ps_end = 345000
kc = 0.091
ks= 0.117

#population equation
pc = lambda t: (pc_end * np.exp(-kc * t)) + pc_start
ps = lambda t: ps_end/(1+((ps_end/ps_start)-1)*np.exp(-ks * t))

t = np.arange(0,101)
#rfe needed for population of suburbs > 35% of city
rfe = lambda t: ps(t) - (pc(t)*1.35)

#plot graph
plt.plot(t, pc(t), label = "City X, $P_{c}(t)$")
plt.plot(t, ps(t), label = "Suburb Y, $P_{s}(t)$")
plt.plot(t, rfe(t), 'k--', label="RFE")
plt.title("Population vs Year")
plt.xlabel("Time (years)")
plt.ylabel("Population")
plt.legend(loc = "best")

#find root using bisection method
xr, num_iter = eng.bisection(rfe, 0, 100, 1)
print(f"Root: {xr:.0f}")

#plot root on graph
plt.plot(xr, rfe(xr), 'r*', label=f"Root = {xr:.0f}")

print(f"During the year {2000+round(xr)}, the suburbs will become 35% larger than the city. The city population is {pc(xr):,.0f} and the suburb population is {ps(xr):,.0f}.")

plt.legend()
plt.show()


