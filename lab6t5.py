# -*- coding: utf-8 -*-
"""
Created on Tue Apr 15 16:19:15 2025

@author: ann
"""

import numpy as np
from modules import marks_calc_34599576
    
#import data from file ENG1014studentmarks.txt
student_data = np.genfromtxt("ENG1014studentmarks.txt", dtype = int, encoding = "utf-8", skip_header=1)

#extract data needed
id_num = student_data[:,0]
lab = student_data[:,1:11]
assignment = student_data[:,11]
quiz = student_data[:,12]
exam = student_data[:,13]

#allow user to input student ID
student_id = int(input("Please enter your student ID: "))

#check for existance of student ID
for i in range (len(id_num)):
    if id_num[i] == student_id:
        student_lab = lab[i]
        student_assignment = assignment[i]
        student_quiz = quiz[i]
        student_exam = exam[i]
        break

#call for marks_calc_34599576()function to calculate the final marks and grade of the student
final_mark, grade = marks_calc_34599576(student_lab,student_assignment, student_quiz, student_exam)

#display all the marks for lab
print("Lab Mark for Each Week:", end = " ")

for k in range(len(student_lab)):
    if k == len(student_lab)-1:
        print(f"{student_lab[k]}")
    else:
        print(f"{student_lab[k]}", end=", ")
    
#display other marks
print(f"Assignment Mark: {student_assignment}")
print(f"Quiz and Test Mark: {student_quiz}")
print(f"Final exam: {student_exam}")
#display final mark
print(f"Your final mark is {final_mark}, with grade: {grade}")