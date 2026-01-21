import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Load CSV (keep only relevant columns)
df = pd.read_csv("nndc_nudat_data_export.csv")

#get the limits for drawing the magic number lines
magic_numbers = [8,20,28,50,82,126]
mg_lim = {}
for mg in magic_numbers:
    mg_z = df[df['n'] == mg]['z'] #get the zrange for all neutron magic numbers
    mg_n = df[df['z'] == mg]['n'] #get the nrange for all proton magic numbers
    mg_lim[mg] = {'xmin': float(mg_n.min())-1, 'xmax': float(mg_n.max())+1, 'ymin': float(mg_z.min())-1, 'ymax': float(mg_z.max())+1}

# Convert dataframe to array of triples
arr = df.to_numpy()

# Find max indices
max_n = df['n'].max()
max_z = df['z'].max()

# Initialize full 2D grid with NaNs
grid = np.full((max_z + 1, max_n + 1), np.nan)

# Fill in grid values
for z, n, val in arr:
    grid[int(z), int(n)] = val/1000

# Define colormap: NaNs = white
cmap = plt.cm.turbo
cmap.set_bad(color='white')

# Mask missing data
masked_grid = np.ma.masked_invalid(grid)

# Plot
fig, ax = plt.subplots(figsize=(9, 6))
myLineStyle = "--"

#plot the dashed lines for the magic numbers
for mg in magic_numbers:
    if (mg < 100):
        ax.axhline(y=mg, xmax=mg_lim[mg]['xmin']/max_n, linestyle=myLineStyle, color='gray', linewidth=0.5)
        ax.axhline(y=mg, xmin=mg_lim[mg]['xmax']/max_n, linestyle=myLineStyle, color='gray', linewidth=0.5)
    ax.axvline(x=mg, ymax=mg_lim[mg]['ymin']/max_z, linestyle=myLineStyle, color='gray', linewidth=0.5)
    ax.axvline(x=mg, ymin=mg_lim[mg]['ymax']/max_z, linestyle=myLineStyle, color='gray', linewidth=0.5)

x = np.arange(-0.5,max_n + 1.5)  # bin edges for N
y = np.arange(-0.5,max_z + 1.5)  # bin edges for Z

#plot the grid
c = ax.pcolormesh(x, y, masked_grid, cmap=cmap, shading='auto',vmin=0.1,vmax=4)

# Labels
ax.set_xlabel("Neutron Number (N)",fontsize=15)
ax.set_ylabel("Proton Number (Z)",fontsize=15)
ax.tick_params(axis='both', labelsize=13)

# Colorbar
cbar = fig.colorbar(c, ax=ax, pad=0.005)
cbar.ax.tick_params(labelsize=13)  # tick label size
cbar.set_label("$E(2^+_1)$ [MeV]", fontsize=15)  # axis label size

plt.tight_layout()
plt.show()