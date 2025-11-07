# -*- coding: utf-8 -*-
"""
Created on Tue Apr 15 17:12:28 2025

@author: ann
"""

import numpy as np

def marks_calc_34599576(lab_marks,assignment_marks,quiz_marks,exam_marks):
    
    """
    This function is used to calculate the final mark for the student 
       
    Args:
           lab_marks (array): Array of 10 weekly lab marks (each out of 10)
           assignment_marks (int): Single assignment mark (out of 10)
           quiz_marks (int): Quiz/test mark (out of 15)
           exam_marks (int): Final exam mark (out of 100)
           
    Returns:
        final_mark (int): Rounded final mark (0-100) calculated 
        grade (str): Final grade according to standards
       """
       
    lab_final = 0
    #sum all lab marks
    for i in range (10):
        lab_final += (lab_marks[i]/10 * 2.5)

    #calculate for other marks
    ass_final = assignment_marks/10 * 10
    quiz_final = quiz_marks/15 * 15
    exam_final = exam_marks/100 * 50
    
    #calculate final marks without rounding
    initial_final_mark = lab_final + ass_final + quiz_final + exam_final 
    
    #get final mark to nearest integer
    final_mark = round(initial_final_mark)
    
    #get grade according to final mark
    if final_mark >= 80:
        grade = "HD"
    elif 70 <= final_mark < 80:
        grade = "D"
    elif 60 <= final_mark < 70:
        grade = "C"
    elif 50 <= final_mark < 60:
        grade = "P"
    else:
        grade = "N"
        
    return final_mark, grade   