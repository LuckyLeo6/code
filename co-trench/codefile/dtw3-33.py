import numpy as np
import matplotlib.pyplot as plt
from dtw import dtw
import pandas as pd

from Tonggou import *
# We define two sequences x, y as numpy array
# where y is actually a sub-sequence from x
# 从Excel文件读取数据
def dtw_function(data_dict):
    d=0

    #print("data_dict", data_dict.items())
    vectors = []
    for file, sheets in data_dict.items():
        for sheet_name, data in sheets.items():
            vectors.append(data.iloc[:, 0].values)

    for i in range(len(vectors)):
        for j in range(len(vectors)):
            if i == j:
                continue
            x_data = vectors[i]
            y_data = vectors[j]

            # 直接使用 numpy.ndarray 对象，无需使用 iloc
            x = np.array(x_data).flatten().reshape(-1, 1)
            y = np.array(y_data).flatten().reshape(-1, 1)

            euclidean_norm = lambda x, y: np.abs(x - y)

            d, cost_matrix, acc_cost_matrix, path = dtw(x, y, dist=euclidean_norm)
    return d







"""
# Set figure size
plt.figure(figsize=(8, 6))

# Create a subplot with a single plot
ax = plt.subplot(1, 1, 1)

# Use a custom colormap with softer colors
cmap = plt.get_cmap('YlGnBu')  # Change to a colormap that suits your preference
vmin = np.min(acc_cost_matrix)
vmax = np.max(acc_cost_matrix)

im = ax.imshow(acc_cost_matrix.T, origin='lower', cmap=cmap, interpolation='nearest', vmin=vmin, vmax=vmax)

plt.xticks([])  # Remove x-axis labels
plt.yticks([])  # Remove y-axis labels

# Add colorbar with customized color limits
cbar = plt.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
cbar.set_label('')  # Remove label
cbar.set_ticks([])  # Remove ticks

# Plot the path with a softer color
plt.plot(path[0], path[1], color='#FF7F50', linestyle='-', linewidth=2)  # Change color as needed

# Adjust layout to center the image
plt.tight_layout()
plt.savefig("dtw.png")
plt.show()
"""

