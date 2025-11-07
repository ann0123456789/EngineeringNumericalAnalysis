# -*- coding: utf-8 -*-
"""
Created on Fri Mar  7 21:20:54 2025

@author: ann
"""
import numpy as np


#Question a
t = -1 * np.log(0.82) * (5840/np.log(2))
print(f"Carbon-14: {np.round(int(t))} years")



#Question b
oxygen_half_life_in_hour = 26.46 / 60 / 60

species = np.array(["Paracetamol","Iodine-131","Oxygen-19"])
halflife = np.array([1.9,54.4, oxygen_half_life_in_hour])
percent = np.array([0.38,0.15,0.07])

t = -1 * np.log(percent) * ((halflife)/np.log(2))

print(f"{species[0]}: {np.round(t[0],1)} hours")
print(f"{species[1]}: {np.round(t[1]):.0f} hours")
print(f"{species[2]}: {np.round(t[2],4)} hours")
