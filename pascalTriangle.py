#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Dec  9 11:10:40 2026

@author: valentinedikh
"""

import math
import numpy as np
import matplotlib.pyplot as plt

def plot_pascal_pyramid(layers):
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')

    x_coords, y_coords, z_coords, values = [], [], [], []
    total_balls = 0

    # Loop through each layer from top (0) to bottom (layers - 1)
    for n in range(layers):
        for i in range(n + 1):
            for j in range(n + 1 - i):
                k = n - i - j
                
                # Calculate the trinomial coefficient (number inside the ball)
                val = math.factorial(n) // (math.factorial(i) * math.factorial(j) * math.factorial(k))
                values.append(val)
                total_balls += 1

                # Calculate 3D coordinates for tight sphere packing
                # Center each triangular layer around (0, 0)
                x = j + 0.5 * i - 0.5 * n
                y = (i - n / 3.0) * (np.sqrt(3) / 2.0)
                z = -n * np.sqrt(2 / 3.0) # Negative so layer 0 is at the top

                x_coords.append(x)
                y_coords.append(y)
                z_coords.append(z)

                # Print the trinomial number directly onto each ball
                # ax.text(x, y, z, str(val), color='black', fontsize=9, 
                #        ha='center', va='center', weight='bold')

    # Plot the balls as large 3D scatter points colored by their value
    scatter = ax.scatter(x_coords, y_coords, z_coords, c=values, cmap='viridis', 
                         s=800, alpha=0.85, edgecolors='black')

    # Clean up the axes and add a title
    ax.set_title(f"Pascal Pyramid ({layers} Layers | {total_balls} Total Balls)", fontsize=14)
    ax.set_axis_off() # Hides the 3D grid box for a cleaner look
    plt.colorbar(scatter, ax=ax, shrink=0.5, label='Trinomial Value')
    
    plt.show()

# --- SELECT YOUR AMOUNT OF BALLS HERE ---
# Note: Total balls = layers * (layers + 1) * (layers + 2) / 6
# 1 layer = 1 ball | 3 layers = 10 balls | 4 layers = 20 balls | 5 layers = 35 balls
selected_layers = 7 
plot_pascal_pyramid(selected_layers)