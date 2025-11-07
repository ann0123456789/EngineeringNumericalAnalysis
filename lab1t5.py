# -*- coding: utf-8 -*-
"""
Created on Fri Mar  7 22:18:47 2025

@author: ann
"""

import numpy as np

#Matrix X
array1 = np.arange(1,11)

x = array1 ** 2

print(f"The matrix X is:\n {x}\n")


#Matrix Y
r1 = x[1::3]
r2 = np.sqrt(r1)
r3 = np.absolute(r1-r2)
r4 = r3 * r2

y1 = np.vstack([r1,r2,r3,r4])
r5 = np.mean(y1, axis=0)

y = np.vstack([y1,r5])

print(f"The matrix Y is:\n{y}")