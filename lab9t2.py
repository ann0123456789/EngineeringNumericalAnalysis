# -*- coding: utf-8 -*-
"""
Created on Tue May 13 14:05:56 2025

@author: lim sweet ann
"""

import numpy as np
import eng1014 as eng

#initialize variables needed
g = 9.81
T = 50000
m0 = 1200
r = 0.6
tb = 45

#declare functions given
m = lambda t : m0 * (1- (r*t)/tb)
a = lambda t : (T - m(t)*g) / m(t)

v = lambda t: (tb/(m0 * r)) * (g*m(t) - g*m0 - T*np.log(m(t)/m0))


#composite trapezoidal rule
start = 0
end = 45
point = 100

I = eng.comp_trap(a, start, end, point)

print(f"Composite Trapezoidal rule with 100 points: {I:.6f} m/s")

#slice down points for each simpson's rule
t_array = np.linspace(0, 45, 100)
t_13 = t_array[:97]
t_38 = t_array[-4:]

a_13 = a(t_13)
a_38 = a(t_38)


#combination of composite Simpson’s ⅓ and ⅜ rules with 100 points
I_13 = eng.comp_simp13_vector(t_13, a_13)
I_38 = eng.simp38_vector(t_38, a_38)

combination = I_13 + I_38

print(f"Combination of composite Simpson’s ⅓ and ⅜ rules with 100 points: {combination:.6f} m/s")


#exact velocity
velocity = v(tb)
print(f"Exact velocity at burnout: {velocity:.6f} m/s")

