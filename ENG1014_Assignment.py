# ENG1014 Assignment 2025 Template File

# ENG1014_Assig_S12025.py
# Student Name: Lim Sweet Ann
# Student ID: 34599576
# Date: 5/5/2025

# When all cells are run as written, this file should print all values and produce all plots required for the assignment.
# The cells where data should be imported and / or a figure generated are indicated below.

#%% Cell 0 - Import libraries
import numpy as np
import matplotlib.pyplot as plt
import eng1014 as eng
import numpy.polynomial.polynomial as nppoly
from datetime import datetime
#%% Cell 1 - Q1
print("Question 1")

# Import pH_neutralisation_(Sept).csv
ph_data = np.genfromtxt("pH_neutralisation_Sept.csv", delimiter = ",", dtype = float, encoding = "utf-8", skip_header = 1)

inlet = ph_data[:43200,1]
outlet = ph_data[:43200,2]
outlet_flowrate = ph_data[:43200,3]

# check for negative value
neg_flowrate_bool = outlet_flowrate < 0
neg_flowrate = outlet_flowrate[neg_flowrate_bool]
neg_flow_rounded = np.round(neg_flowrate, 2)

# find mode offset value
unique_neg_flowrate = np.unique(neg_flow_rounded)
count = np.zeros(np.size(unique_neg_flowrate))
for num in neg_flow_rounded:
    for i in range (len(unique_neg_flowrate)):
        if num == unique_neg_flowrate[i]:
            count[i] += 1
            

max_count = np.max(count)
max_count_index = np.argmax(count)
offset = unique_neg_flowrate[max_count_index]
print(f"Offset: {offset:.2f} L/min")


# plot histogram
plt.figure (1, figsize=(10, 6))
plt.hist(neg_flow_rounded, bins=20)
plt.xlabel("Flowrate (L/min)")
plt.ylabel("Count")
plt.title("Histogram of Negative Flowrate Readings")
plt.show()

# correct all values from offset
corrected_flowrate = outlet_flowrate + np.abs(offset)

# under threshold
corrected_flowrate[corrected_flowrate < 0.001] = 0.0

# count zero values
num_zeros = np.sum(corrected_flowrate == 0)
print(f"Number of zero flowrate values after correction: {num_zeros}")


dates = np.genfromtxt("pH_neutralisation_Sept.csv", delimiter = ",", dtype = str, encoding = "utf-8", skip_header = 1, usecols = 0)
dates = dates[:43200]

# retrieve for date using datetime function
date_format = np.array([])
for date in dates:
    try:
        date_str = datetime.strptime(date, '%m/%d/%Y %H:%M')
    except ValueError:
        date_str = datetime.strptime(date, '%m/%d/%Y %H:%M:%S')
        
    date_format = np.append(date_format, date_str)

date_axis = np.arange(0, len(date_format), 1440) 
date_label = np.arange(1, len(date_axis) + 1)

# plot for subplot
plt.figure (2, figsize=(10,8))
# first subplot
plt.subplot(3,1,1)
plt.plot(date_format, inlet, 'ro', label = "Inlet pH", ms = 2)
plt.plot(date_format, outlet, 'bo', label = "Outlet pH", ms = 2)
plt.title("Inlet and Outlet pH against Date")
plt.xlabel("Date (Sept 2024)")
plt.ylabel("pH value")
plt.xticks(date_format[date_axis], date_label)
plt.legend(loc = "best")
plt.margins(0)

# second subplot
ph_diff = outlet - inlet
plt.subplot(3,1,2)
plt.plot(date_format, ph_diff, 'go', label = "pH difference", ms = 2)
plt.title("pH Difference against Date")
plt.xlabel("Date (Sept 2024)")
plt.ylabel("pH difference")
plt.xticks(date_format[date_axis], date_label)
plt.margins(0)

# third subplot
plt.subplot(3,1,3)
plt.plot(date_format, corrected_flowrate, label = "Cleaned Outlet Flowrate")
plt.title("Cleaned Outlet Flowrate against Date")
plt.xlabel("Date (Sept 2024)")
plt.ylabel("Cleaned Outlet Flowrate")
plt.xticks(date_format[date_axis], date_label)
plt.margins(0)

plt.tight_layout()

# get operating periods
operating = corrected_flowrate > 0

# get adjusting periods
adjusting = np.abs(ph_diff) > 0.5

# get total minutes (each row = 1 minute)
total_operating = np.sum(operating)
total_adjusting = np.sum(adjusting)

total_ad_and_op = total_operating + total_adjusting

print(f"\nTotal number of minutes when system is operating: {total_operating} minutes")
print(f"Total number of minutes when system is adjusting: {total_adjusting} minutes")
print(f"Total number of minutes when system is operating and adjusting: {total_ad_and_op} minutes")

#%% Cell 2 - Q2
print("\nQuestion 2")

# Use your cleaned data from Q1
# initialize constants 
mw_acid = 36.5 
mw_base = 40.0
target = 7
# difference between the target and inlet hydrogen ion concentration
diff = lambda inlet : np.abs(10**(-1 * target) - 10**(-1 * inlet))

dosing_rate = np.array([])

# check for dosing rate
for in_pH in range (len(inlet)):
    if inlet[in_pH] > 8:
        dosing = corrected_flowrate[in_pH] * diff(inlet[in_pH]) * mw_acid
    elif inlet[in_pH] < 6:
        dosing = corrected_flowrate[in_pH] * diff(inlet[in_pH]) * mw_base
    else:
        dosing = 0
    dosing_rate = np.append(dosing_rate, dosing)

# plot for graph
plt.figure (3, figsize=(8,6))
plt.plot(date_format, dosing_rate, 'r', label = "Dosing Rate")
plt.xlabel("Date (Sept 2024)")
plt.ylabel("Required Chemical Dosing Rate, $R(t)$ (g/min)")
plt.title("Required Chemical Dosing Rate against Date")
plt.xticks(date_format[date_axis], date_label)
plt.legend(loc = "best")
plt.tight_layout()
plt.margins(0)

# get total chemical used for each minutes in the sample through integration
x_minutes = np.arange(0, len(dosing_rate))  

total_grams = eng.comp_trap_vector(x_minutes, dosing_rate)
print(f"Total chemical used in the month: {total_grams:.4f} g")
gram = eng.simp38_vector(x_minutes, dosing_rate)
total_grams_simple = np.sum(dosing_rate)
print(total_grams_simple)

# get days
for date in range (len(dates)):
    dates[date] = dates[date].split(' ')[0]
    
unique_days = np.unique(dates)
usage_per_day = np.zeros(np.size(unique_days))

# get daily chemical usage
for uniq in range(len(unique_days)):
    day = unique_days[uniq]
    total_per_day = 0.0
    for date_usage in range(len(dates)):
        if dates[date_usage] == day:
            total_per_day += dosing_rate[date_usage]
    usage_per_day[uniq] = total_per_day
        
# get daily chemical usage in mg
usage_mg = usage_per_day * 1000

# get total cost using the tiered pricing scheme
total_cost = 0
for u in range (len(usage_mg)):
    if usage_mg[u] <= 500:
        cost = usage_mg[u] * 0.02
    else:
        cost = 500 * 0.02 + (usage_mg[u] - 500) * 0.015
    total_cost += cost

print(f"Total chemical cost for the month: ${total_cost:.2f}")

#%% Cell 3 - Q3
print("\nQuestion 3")

# Import strong_acid_strong_base.csv
acid_base_data = np.genfromtxt("strong_acid_strong_base.csv", delimiter = ",", dtype = float, encoding = "utf-8", skip_header = 1)
volume = acid_base_data[:301,0]
measured_pH = acid_base_data[:301,1]

# get pH range for pH between pH 2.1 and pH 13.5
pH_range_bool = np.logical_and(measured_pH >= 2.1, measured_pH <= 13.5)

pH_range = measured_pH[pH_range_bool] 
volume_range = volume[pH_range_bool]

# regions
# region 1
slow_increase_bool = volume_range < 22.5
slow_increase_volume = volume_range[slow_increase_bool]
slow_increase_pH = pH_range[slow_increase_bool]

# region 2
sharp_rise_bool = np.logical_and(volume_range >= 22.5, volume_range <= 27.5)
sharp_rise_volume = volume_range[sharp_rise_bool]
sharp_rise_pH = pH_range[sharp_rise_bool]

# region 3
plateau_bool = volume_range > 27.5
plateau_volume = volume_range[plateau_bool]
plateau_pH = pH_range[plateau_bool]

# region 1: quadratic equation
# find coefficient
quadratic_equation = nppoly.polyfit(slow_increase_volume, slow_increase_pH, 2) 

# region 2: cubic equation
# find coefficient
cubic_equation = nppoly.polyfit(sharp_rise_volume, sharp_rise_pH, 3) 

# region 3: saturation-growth model
plateau_volume_lin = 1/plateau_volume
plateau_pH_lin = 1/plateau_pH

a0, a1, r2 = eng.linreg(plateau_volume_lin, plateau_pH_lin)

alpha = 1/a0
beta = a1*alpha

plateau_pH_sat = lambda x: alpha*x / (beta + x)


# justification for model selected
print("Region 1 (Buffering): A quadratic model was chosen because the pH is increases slowly and non-linearly with volume. This fits the little curvature in the experimental data.")
print("\nRegion 2 (Equivalence point): A cubic model was used to represent the sharp rise in pH near the equivalence point. This fits the steep inflection and non-linear behavior accurately.")
print("\nRegion 3 (Post-neutralisation): A saturation-growth model was selected because it reflects the physical behavior of the system where additional base causes minimal pH change, approaching an asymptote.\n")


def estimated_pH(volume_added):
    """
    Estimate the pH of the neutralisation process for a given volume of base added using 
        piecewise functions choosen
    
    Args:    
        volume_added: volume of base added (in mL) for which the pH should be estimated

    Returns:
        pH: estimated pH value corresponding to the given volume
    """
    if volume_added < 22.5:
        pH = nppoly.polyval(volume_added, quadratic_equation)
    elif 22.5 <= volume_added <= 27.5:
        pH = nppoly.polyval(volume_added, cubic_equation)
    else:
        pH = plateau_pH_sat(volume_added)

    return pH

# get predicted pH
volume_tested = np.array([22,24,26,28])
pH_tested = np.zeros(np.size(volume_tested))

for v in range(len(volume_tested)):
    pH_tested[v] = estimated_pH(volume_tested[v])
    print(f"Predicted pH for volume {volume_tested[v]:.2f} mL: {pH_tested[v]:.4f}")
    
# root finding for pH = 7
target = 7
rfe =  lambda v: nppoly.polyval(v, cubic_equation) - target

# bisection method
xl, xu = 22.5, 27.5
xr, num_iter = eng.bisection(rfe, xl, xu, (1e-6))

print(f"Volume of base required to reach pH {target}: {xr:.4f} mL")

# plot for graph
plt.figure (4, figsize=(10,8))
plt.plot(volume, measured_pH, 'ko', ms = 4, label = "Original Data")
#plt.plot(volume_range, pH_range, 'ko', ms = 4, label = "Original Data")
plt.plot(slow_increase_volume, nppoly.polyval(slow_increase_volume, quadratic_equation), 'r', label = f"$pH = {quadratic_equation[2]:.2f} * Volume^2 + {quadratic_equation[1]:.2f} * Volume + {quadratic_equation[0]:.2f}$")
plt.plot(sharp_rise_volume, nppoly.polyval(sharp_rise_volume, cubic_equation), 'b', label = f"$pH = {cubic_equation[3]:.2f} * Volume^3 + {cubic_equation[2]:.2f} * Volume^2 + {cubic_equation[1]:.2f} * Volume + {cubic_equation[0]:.2f}$")
plt.plot(plateau_volume, plateau_pH_sat(plateau_volume), 'g', label = f"$pH = {alpha:.2f} * Volume / ({beta:.2f} + Volume)$")
plt.plot(xr, target, 'ro', label=f'pH = {target}, Volume = {xr:.4f} mL')

plt.xlabel("Volume (mL)")
plt.ylabel("pH")
plt.title("Piecewise Model of pH against Volume")
plt.legend(loc='upper center', bbox_to_anchor=(0.5, -0.1))

#%% Cell 4 - Q4
print("\nQuestion 4")
# No data file required for this question

# initialize variables needed
target_height = 0.01
k = 0.15

dhdt = lambda t,h: -k * np.sqrt(max(h, 0))
tspan = np.array([0,100])
h0 = 1.0
step = 0.1

# perform Euler's method
t_euler, h_euler = eng.euler(dhdt, tspan, h0, step)

    
target_time = 0
# loop through the height array to find the first index where height <= 0.01
for height in range(len(h_euler)):
    if h_euler[height] <= 0.01:
        target_time = t_euler[height] 
        break  

# print the total time
print(f"Time required to reduce the height to 0.01 m or less: {target_time:.2f} s")

# Iinvestigate using different time steps
step2 = 0.5
step3 = 1.0

# perform Euler's method 
t_euler2, h_euler2 = eng.euler(dhdt, tspan, h0, step2)
t_euler3, h_euler3 = eng.euler(dhdt, tspan, h0, step3)

# loop through the height array to find the first index where height <= 0.01 using different steps 
target_time2 = 0
for height2 in range(len(h_euler2)):
    if h_euler2[height2] <= 0.01:
        target_time2 = t_euler2[height2] 
        break  
    
target_time3 = 0
for height3 in range(len(h_euler3)):
    if h_euler3[height3] <= 0.01:
        target_time3 = t_euler3[height3] 
        break  
    
print(f"Drain time with step = {step2:.2f} s: {target_time2:.2f} s")
print(f"Drain time with step = {step3:.2f} s: {target_time3:.2f} s")

print("\nAs the time step increases, the solution becomes less accurate.")
print("Smaller time steps produce smoother and more accurate height curves.")

# plot for different time steps
plt.figure (5, figsize=(8,5))
plt.plot(t_euler, h_euler, 'r-', label = "dt = 0.1 s")
plt.plot(t_euler2, h_euler2, 'b-', label = "dt = 0.5 s")
plt.plot(t_euler3, h_euler3, 'g-', label = "dt = 1.0 s")
plt.xlabel('Time (s)')
plt.ylabel('Height (m)')
plt.title("Height vs Time for Different Time Steps")
plt.xlim(0,15) 
plt.legend(loc = 'best')
plt.tight_layout()

# theoretical drain time
t_drain = 2/k * (np.sqrt(h0) - np.sqrt(target_height))
print(f"\nTheoretical drain time: {t_drain:.2f} s")

# percentage error
error1 = np.abs(target_time - t_drain) / t_drain * 100
error2 = np.abs(target_time2 - t_drain) / t_drain * 100
error3 = np.abs(target_time3 - t_drain) / t_drain * 100

print(f"dt = {step:.2f} s , Percentage error = {error1:.2f} %")
print(f"dt = {step2:.2f} s , Percentage error = {error2:.2f} %")
print(f"dt = {step3:.2f} s , Percentage error = {error3:.2f} %")


target_error = 0.1
error = 100
max_step = 0.2
step_size_array = []
error_array = []

# find for percentage error < 0.1
while error > target_error:
    max_step /= 2
    t_euler_max_step, h_euler_max_step = eng.euler(dhdt, tspan, h0, max_step)
    t_numerical = 0
    for h in range(len(h_euler_max_step)):
        if h_euler_max_step[h] <= 0.01:
            t_numerical = t_euler_max_step[h] 
            break 
    error = np.abs(t_numerical - t_drain) / t_drain * 100
    error_array.append(error)
    step_size_array.append(max_step)

print(f"\nMaximum step size for < 0.1% error: {max_step:.6f} s")
print(f"Final numerical drain time: {t_numerical:.6f} s")
print(f"Percentage error: {error:.6f} %") 

# percentage error & time step size in log base
step_log = np.log(step_size_array)
error_log = np.log(error_array)

# plot for log-log graph
plt.figure (6)
plt.plot(step_log, error_log)
plt.xlabel("Time Step Size (s)")
plt.ylabel("Percentage Error (%)")
plt.title("Log-Log Plot of Percentage Error vs Time Step Size")

# investigate slope of plot
a0_log, a1_log, r2_log = eng.linreg(step_log, error_log)

print(f"\nSlope of log-log plot: {a1_log}")

print("The slope of the log-log plot is approximately 1, which indicates that the error is proportional to the step size.")
print("This proved that Euler’s method has first-order accuracy, as it uses a linear (first-order) Taylor expansion to approximate the next point.")
