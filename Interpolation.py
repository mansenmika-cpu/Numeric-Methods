import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import interp1d



# Nitrogen (N) Data
EC_list_N = np.array([0.1, 0.2, 0.4, 0.8, 1.2, 1.6, 2.0, 3.0])
N_list = np.array([7.5, 15, 30, 60, 100, 140, 180, 275])

# Phosphorus (P) Data
EC_list_P = np.array([0.1, 0.5, 1.0, 2.0])
P_list = np.array([0.4, 2, 6, 13])

# Potassium (K) Data
EC_list_K = np.array([0.05, 0.1, 0.3, 0.5, 1.0, 1.5, 2.0])
K_list = np.array([1, 6, 18, 30, 60, 90, 160])


# --- 2. Create Interpolation Functions ---

# Create a single set of smooth X-values that covers the entire range [0.05 to 3.0]
# This ensures all three lines are calculated and drawn across the relevant domain.
x_min = min(EC_list_N.min(), EC_list_P.min(), EC_list_K.min())
x_max = max(EC_list_N.max(), EC_list_P.max(), EC_list_K.max())
x_smooth = np.linspace(x_min, x_max, 500)

# Create the interpolation functions
N_ppm_func = interp1d(EC_list_N, N_list, kind='linear', fill_value="extrapolate")
P_ppm_func = interp1d(EC_list_P, P_list, kind='linear', fill_value="extrapolate")
K_ppm_func = interp1d(EC_list_K, K_list, kind='linear', fill_value="extrapolate")

# Calculate the smooth Y-values for plotting
N_smooth = N_ppm_func(x_smooth)
P_smooth = P_ppm_func(x_smooth)
K_smooth = K_ppm_func(x_smooth)


# --- 3. Plot the Three Graphs on One Diagram ---
plt.figure(figsize=(12, 7))

# Plot N concentration vs. EC
plt.plot(x_smooth, N_smooth,
         color='green',
         linestyle='-',
         linewidth=2,
         label='Nitrogen (N)')
plt.scatter(EC_list_N, N_list, color='darkgreen', marker='o', s=50, zorder=5)


# Plot P concentration vs. EC
plt.plot(x_smooth, P_smooth,
         color='orange',
         linestyle='--',
         linewidth=2,
         label='Phosphorus (P)')
plt.scatter(EC_list_P, P_list, color='darkorange', marker='s', s=50, zorder=5)


# Plot K concentration vs. EC
plt.plot(x_smooth, K_smooth,
         color='blue',
         linestyle=':',
         linewidth=2,
         label='Potassium (K)')
plt.scatter(EC_list_K, K_list, color='darkblue', marker='^', s=50, zorder=5)


# Add labels, title, and legend
plt.title('Relationship between Electrical Conductivity (EC) and Nutrient Concentration (N, P, K)')
plt.xlabel('Electrical Conductivity (EC) in dS/m (Decisiemens/meter)')
plt.ylabel('Nutrient Concentration (ppm)')
plt.legend()
plt.grid(True, linestyle='--', alpha=0.7)
plt.xlim(x_min, x_max) # Set X-axis limits to the range of your data
plt.ylim(0, max(N_list.max(), K_list.max()) * 1.1) # Set Y-axis limit for better visualization
plt.show()