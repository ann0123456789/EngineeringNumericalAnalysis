# -*- coding: utf-8 -*-
"""
Created on Tue Apr 15 15:18:59 2025

@author: lim sweet ann
"""

import numpy as np

#import data from file distances.txt
planet_data = np.genfromtxt("distances.txt", dtype = str, encoding = "utf-8", skip_header=1)


#Question A
#extract data from array
planet = planet_data[:,0]
distance = np.astype(planet_data[:,1], int)
velocity = np.astype(planet_data[:,2], float)


#Question B
#lambda function for radial acceleration
accel_calc = lambda dis, velo : ((velo*1000)**2)/(dis*1000)


#Question C
#calculate radial acceleration for each planet
radial_acc = accel_calc(distance, velocity)


#Question D
heading = np.array(["Planet No#", "Distance (km)", "Velocity (km/s)", "Radial Accel (m/s^2)"])
#formating the table 
print(f"{heading[0]:10s} {heading[1]:>20s} {heading[2]:>20s} {heading[3]:>25s}")

#print all planet data in a well formatted table
for i in range (len(planet)):
    print(f"{i+1:>10d} {distance[i]:>20d} {velocity[i]:>20.2f} {radial_acc[i]:>25.2e}")
        
