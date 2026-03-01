# ChatGPT was used for research purposes in developing the code for this IA. All the code was human written. 

import numpy as np 
import matplotlib.pyplot as plt 
from scipy.interpolate import CubicSpline 
from sympy import symbols, expand 

x = symbols('x') 

# Load from data.txt (or in other words, the day and price values for bitcoin). 
data = np.loadtxt("data.txt") 
x_vals = data[:,0] 
y = data[:,1] 

# Compute natural cubic spline, retrieve the coefficients. 
cs = CubicSpline(x_vals, y, bc_type='natural') 
coeffs = cs.c 
  
# Expand the polynomials between data points and output them. 
with open("cubicspline.txt", "w") as out: 
for i in range(len(x_vals)-1): 
c0 = coeffs[0, i] 
c1 = coeffs[1, i] 
c2 = coeffs[2, i] 
c3 = coeffs[3, i] 
xi = x_vals[i] 

poly = expand(c0*(x - xi)**3 + c1*(x - xi)**2 + c2*(x - xi) + c3) 

out.write(f"{str(poly).replace("**", "^").replace("*", "")}"+r" \left\{"+f"{xi}<=x<={xi+1}" + r'\right\}' + "\n") 
