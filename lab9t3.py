# -*- coding: utf-8 -*-
"""
Created on Tue May 13 14:36:00 2025

@author: lim sweet ann
"""

import numpy as np
import matplotlib.pyplot as plt
import eng1014 as eng

#extract data from TensileData.csv
tensile = np.genfromtxt("TensileData.csv", delimiter = ",", dtype = float, encoding = "utf-8", skip_header = 1)

strain = tensile[:,0]
stress = tensile[:,1]

#first subplot
plt.figure(figsize=(8,8))
plt.subplot(2,1,1)
plt.plot(strain, stress, label = "")
plt.xlabel("Strain")
plt.ylabel("Stress (MPa)")
plt.title("Stress-Strain Curve")


#get instantaneous energy for each strain data points
energy = np.zeros(np.size(strain))

for i in range(1, len(strain)):
    energy[i] = eng.comp_trap_vector(strain[:i+1], stress[:i+1])
    
#second subplot
plt.subplot(2,1,2)
plt.plot(strain, energy, label = "Cumulative Energy Absorbed")
plt.plot(strain[-1], energy[-1], 'ko', label = f"Final Total Energy: {energy[-1]:.2f} $MJ/m^3$")

plt.xlabel("Strain")
plt.ylabel("Energy ($MJ/m^3$)")
plt.title("Energy Against Strain")
plt.legend(loc = "best")


plt.tight_layout()

