# -*- coding: utf-8 -*-
"""
Created on Thu Mar 20 16:08:13 2025

@author: ann
"""

import numpy as np
import matplotlib.pyplot as plt

#Question A
ticket = np.array([[9000,11000,7000,9000],[80,75,100,80],[36000,32000,95000,77000]])
print(f"Money Earn over the Course of Current Tour:\n{ticket}\n")


#Question B
concert = np.array(["Concert 1","Concert 2","Concert 3", "Concert 4"])
ticket_sales = ticket[0,:] * ticket[1,:]
total_income = ticket_sales + ticket[2,:]


#Question D
plt.bar(concert, total_income, color = ["r","g","b","m"])
plt.xlabel("Concert")
plt.ylabel("Total Income ($)")


#Question C
max_sales = max(total_income)
max_sales_index = np.argmax(total_income)
max_concert = concert[max_sales_index]

plt.title(f"{max_concert} brought in the most money: ${max_sales:,.2f}")


#Question E
print(f"Total Revenue from Merchandise Sales: ${sum(ticket[2,:]):,.2f}")
print(f"Total Revenue from Ticket Sales: ${sum(ticket_sales):,.2f}")



plt.show()




