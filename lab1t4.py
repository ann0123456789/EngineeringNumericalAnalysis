# -*- coding: utf-8 -*-
"""
Created on Fri Mar  7 21:47:07 2025

@author: ann
"""

import numpy as np


A = np.array([[2,9,7,5],[5,3,1,9],[8,7,3,8],[9,6,2,1]])
              
B = np.array([[36],[23],[-5],[4]])

print(f"Matrix A: \n {A}\n")
print(f"Matrix B: \n {B}\n")


#Question 1

transA = np.transpose(A)
print(f"Transpose of A is:\n {transA}\n")


#Question 2
product_of_transA_B = transA@B
print(f"The product of transpose A and B is:\n {product_of_transA_B}\n")


#Question 3
desc_order = np.sort(product_of_transA_B, axis=0)[::-1]
print(f"Descending order of the product of transpose A and B is:\n {desc_order}\n")


#Question 4
square_A = A@A
print(f"The square of matrix A is:\n {square_A}\n")


#Question 5
Q5 = np.vstack([A[1:4,[0,3]]])
print(f"3-by-2 matrix from A is:\n {Q5}\n")


#Question 6
Q6 = np.vstack([A[0:3,1:3]])
print(f"3-by-2 matrix from A is:\n {Q6}\n")


#Question 7
abso = np.absolute(Q5-Q6)
print(f"The absolute difference between two 3-by-2 matrix is:\n {abso}\n")


#Question 8
element_square = abso ** 2
print(f"The element-wise square of the matrix is:\n {element_square}\n")




