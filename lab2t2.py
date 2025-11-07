# -*- coding: utf-8 -*-
"""
Created on Thu Mar 20 15:00:36 2025

@author: ann
"""
import numpy as np


#Question 1
table_title = np.array(["Product Name", "Price", "Storage Space (MB)", "Quantity"])
product = np.array(["Laptop", "Smartphone", "Tablet"])
price = np.array([1999.99, 1099.99, 1009.99])
storage = np.array([2500000.00, 64000.00, 512000.00])
quantity = np.array([10,25,15])

whitespace = np.array([20,10,15,10])
total_whitespace = sum(whitespace)

print(f"{table_title[0]:<{whitespace[0]}}{table_title[1]:^{whitespace[1]}}{table_title[2]:>{whitespace[2]}}{table_title[3]:>{whitespace[3]}}")
print("=" * total_whitespace)

print(f"{product[0]:<{whitespace[0]}}{price[0]:^{whitespace[1]},.2f}{storage[0]:>{whitespace[2]}.2f}{quantity[0]:>{whitespace[3]}}")
print(f"{product[1]:<{whitespace[0]}}{price[1]:^{whitespace[1]},.2f}{storage[1]:>{whitespace[2]}.2f}{quantity[1]:>{whitespace[3]}}")
print(f"{product[2]:<{whitespace[0]}}{price[2]:^{whitespace[1]},.2f}{storage[2]:>{whitespace[2]}.2f}{quantity[2]:>{whitespace[3]}}")


#Question 2
print("")

print(f"{table_title[0]:<{whitespace[0]}}{table_title[1]:^{whitespace[1]}}{table_title[2]:>{whitespace[2]}}{table_title[3]:>{whitespace[3]}}")
print("=" * total_whitespace)

print(f"{product[0]:<{whitespace[0]}}{price[0]:^{whitespace[1]}_.2f}{storage[0]:>{whitespace[2]}.2e}{quantity[0]:>{whitespace[3]}}")
print(f"{product[1]:<{whitespace[0]}}{price[1]:^{whitespace[1]}_.2f}{storage[1]:>{whitespace[2]}.2e}{quantity[1]:>{whitespace[3]}}")
print(f"{product[2]:<{whitespace[0]}}{price[2]:^{whitespace[1]}_.2f}{storage[2]:>{whitespace[2]}.2e}{quantity[2]:>{whitespace[3]}}")