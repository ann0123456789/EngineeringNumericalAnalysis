# -*- coding: utf-8 -*-
"""
Created on Tue Apr  1 13:01:12 2025

@author: lim sweet ann
"""

import numpy as np
import matplotlib.pyplot as plt
from lab4t5_modules import remove_negatives 

#Question A
#import data from file EMGdata.txt
emg_data = np.genfromtxt("EMGdata.txt", delimiter = "\t", dtype = float, encoding = "utf-8", skip_header=1)


#Question B
#extract time and EMG channels from the dataset
time = emg_data[:,0]
ch1 = emg_data[:,1]
ch2 = emg_data[:,2]
ch3 = emg_data[:,3]
ch4 = emg_data[:,4]


#first subplot
plt.figure(figsize=(10, 6))

plt.subplot(2,1,1)
plt.plot(time,ch1, "r", label = "CH1")
plt.plot(time,ch2, "g", label = "CH2")
plt.plot(time,ch3, "b", label = "CH3")
plt.plot(time,ch4, "m", label = "CH4")

plt.title("Four Channels against Time")
plt.xlabel("Time (s)")
plt.ylabel("Channel (mV)")
plt.legend(loc="upper left", bbox_to_anchor=(1,1))


#Question D
#clean CH4 by calling remove_negatives function
ch4_copy = np.copy(ch4)
cleaned_ch4 = remove_negatives(ch4_copy, time)
print(f"Cleaned EMG for channel 4: \nremoved = {cleaned_ch4[2]}, remaining = {cleaned_ch4[3]}")


#Question E
#make a copy of all channels
ch1_copy = np.copy(ch1)
ch2_copy = np.copy(ch2)
ch3_copy = np.copy(ch3)

#call for function remove_negatives for removing unwanted data
cleaned_ch1 = remove_negatives(ch1_copy, time)
cleaned_ch2 = remove_negatives(ch2_copy, time)
cleaned_ch3 = remove_negatives(ch3_copy, time)

#calculate total number of data being removed and remained
removed = cleaned_ch1[2] + cleaned_ch2[2] + cleaned_ch3[2] + cleaned_ch4[2]
remained = cleaned_ch1[3] + cleaned_ch2[3] + cleaned_ch3[3] + cleaned_ch4[3]

#second subplot
plt.subplot(2,1,2)
plt.plot(cleaned_ch1[1],cleaned_ch1[0], "r:", label = "Cleaned CH1")
plt.plot(cleaned_ch2[1],cleaned_ch2[0], "g:", label = "Cleaned CH2")
plt.plot(cleaned_ch3[1],cleaned_ch3[0], "b:", label = "Cleaned CH3")
plt.plot(cleaned_ch4[1],cleaned_ch4[0], "m:", label = "Cleaned CH4")

plt.title(f"Cleaned EMG: removed = {removed}, remaining = {remained}")
plt.xlabel("Time (s)")
plt.ylabel("Channel (mV)")
plt.legend(loc="upper left", bbox_to_anchor=(1,1))

plt.tight_layout()
plt.show()