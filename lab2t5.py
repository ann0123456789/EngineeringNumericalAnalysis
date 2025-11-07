# -*- coding: utf-8 -*-
"""
Created on Thu Mar 20 16:45:38 2025

@author: ann
"""

import numpy as np
import matplotlib.pyplot as plt


volume_hold = 800


#Question A
r = np.arange(2,7.26,0.025)
h = (800 - (2*np.pi*(r**3))/3) / (np.pi * (r**2))


cylin_surface_area = 2 * np.pi * r * h
hemi_surface_area = 2 * np.pi * (r**2)

cylin_cost = cylin_surface_area * 300
hemi_cost = hemi_surface_area * 400

total_cost = cylin_cost + hemi_cost

plt.plot(r,total_cost, 'b', label = "Cost")
plt.xlabel("Radius (m)")
plt.ylabel("Total Cost ($)")


#Question B
min_cost = np.min(total_cost)
print(f"The minimum cost of tank is ${min_cost:,.2f}")


#Question C
index_min_cost = np.argmin(total_cost)
min_r = r[index_min_cost]
print(f"The radius of the minimum cost of the tank is {min_r:.2f}m")


#Question D
min_h = (800 - (2*np.pi*(min_r**3))/3) / (np.pi * (min_r**2))
min_statement = f"The minimum cost is ${min_cost:,.2f}, with the corresponding radius: {min_r:.2f}m and height: {min_h:.2f}m"
plt.title(min_statement)

print(min_statement)


#Question E
plt.plot(min_r, min_cost, 'r*', label=f"Minimum r, Minimum Cost = {min_r:,.2f}m, ${min_cost:.2f}")
plt.legend()

plt.show()
