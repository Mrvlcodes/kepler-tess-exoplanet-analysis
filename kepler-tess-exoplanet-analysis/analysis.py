import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import os

# Create folder for plots
plots_dir = "plots"
if not os.path.exists(plots_dir):
    os.makedirs(plots_dir)

# Load CSV
file_path = "kepler_stellar.csv"
df = pd.read_csv(file_path, comment='#')

# Columns
radius_col = 'radius'
mass_col = 'mass'
temp_col = 'teff'

# Convert to numeric and drop missing
for col in [radius_col, mass_col, temp_col]:
    df[col] = pd.to_numeric(df[col], errors='coerce')
df_clean = df.dropna(subset=[radius_col, mass_col, temp_col])

print("Cleaned dataset preview:")
print(df_clean[[radius_col, mass_col, temp_col]].head())

# ----------------- PLOT 1: Stellar Radius Histogram -----------------
plt.figure(figsize=(10,6))
sns.histplot(df_clean[radius_col], bins=50, kde=True, color='skyblue')
plt.xlabel("Stellar Radius (Solar Radii)")
plt.ylabel("Count")
plt.title("Distribution of Stellar Radii")
plt.grid(True)
plt.savefig(os.path.join(plots_dir, "stellar_radius_distribution.png"))
plt.close()

# ----------------- PLOT 2: Stellar Mass Histogram -----------------
plt.figure(figsize=(10,6))
sns.histplot(df_clean[mass_col], bins=50, kde=True, color='orange')
plt.xlabel("Stellar Mass (Solar Masses)")
plt.ylabel("Count")
plt.title("Distribution of Stellar Masses")
plt.grid(True)
plt.savefig(os.path.join(plots_dir, "stellar_mass_distribution.png"))
plt.close()

# ----------------- PLOT 3: Radius Density -----------------
plt.figure(figsize=(10,6))
sns.kdeplot(df_clean[radius_col], fill=True, color='skyblue', alpha=0.6)
plt.xlabel("Stellar Radius (Solar Radii)")
plt.ylabel("Density")
plt.title("Density of Stellar Radii")
plt.grid(True)
plt.savefig(os.path.join(plots_dir, "stellar_radius_density.png"))
plt.close()

# ----------------- PLOT 4: Mass Density -----------------
plt.figure(figsize=(10,6))
sns.kdeplot(df_clean[mass_col], fill=True, color='orange', alpha=0.6)
plt.xlabel("Stellar Mass (Solar Masses)")
plt.ylabel("Density")
plt.title("Density of Stellar Masses")
plt.grid(True)
plt.savefig(os.path.join(plots_dir, "stellar_mass_density.png"))
plt.close()

# ----------------- PLOT 5: Mass vs Temperature Scatter -----------------
plt.figure(figsize=(10,6))
scatter = plt.scatter(
    df_clean[temp_col],
    df_clean[mass_col],
    c=df_clean[mass_col],
    s=df_clean[radius_col]*20,  # radius as marker size
    cmap='viridis',
    alpha=0.7
)
plt.gca().invert_xaxis()  # H-R diagram convention
plt.xlabel("Effective Temperature (K)")
plt.ylabel("Stellar Mass (Solar Masses)")
plt.title("Mass vs Temperature (Radius = size, Mass = color)")

# Trendline
z = np.polyfit(df_clean[temp_col], df_clean[mass_col], 1)
p = np.poly1d(z)
plt.plot(df_clean[temp_col], p(df_clean[temp_col]), color='red', linestyle='--', label='Trendline')
plt.legend()
cbar = plt.colorbar(scatter)
cbar.set_label("Stellar Mass (Solar Masses)")
plt.grid(True)
plt.savefig(os.path.join(plots_dir, "mass_vs_temp_advanced.png"))
plt.close()

# ----------------- PLOT 6: Correlation Heatmap -----------------
plt.figure(figsize=(6,5))
sns.heatmap(df_clean[[radius_col, mass_col, temp_col]].corr(), annot=True, cmap='coolwarm')
plt.title("Correlation of Stellar Parameters")
plt.savefig(os.path.join(plots_dir, "stellar_correlation_heatmap.png"))
plt.close()

print("\nAll plots saved successfully in 'plots/' folder:")
print(os.listdir(plots_dir))
