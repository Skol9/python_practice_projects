import numpy as np
import matplotlib.pyplot as plt
from PIL import Image
import io
import os

# Parameters
grid_size = 8
num_frames = 30
frames = []

def interpolate(a, b, t):
    return a * (1 - t) + b * t

# Generate Cartesian grid lines
x_vals = np.linspace(-1, 1, grid_size + 1)
y_vals = np.linspace(-1, 1, grid_size + 1)

# Create frames
for frame in range(num_frames):
    t = frame / (num_frames - 1)  # 0 to 1
    fig, ax = plt.subplots(figsize=(5, 5))
    ax.set_aspect('equal')
    ax.axis('off')
    
    # Interpolate each line from cartesian to polar
    for x in x_vals:
        theta = np.linspace(0, 2 * np.pi, 300)
        r_cart = np.ones_like(theta) * x
        r_radial = np.ones_like(theta) * abs(x)
        
        # Create vertical lines in cartesian space
        y = np.linspace(-1, 1, 300)
        x_cart = np.ones_like(y) * x
        
        # Convert to polar coordinates
        r = np.sqrt(x_cart**2 + y**2)
        theta_polar = np.arctan2(y, x_cart)
        
        # Interpolated position
        new_x = interpolate(x_cart, r * np.cos(theta_polar), t)
        new_y = interpolate(y, r * np.sin(theta_polar), t)
        ax.plot(new_x, new_y, color='black', lw=0.8)

    for y in y_vals:
        x = np.linspace(-1, 1, 300)
        y_cart = np.ones_like(x) * y

        r = np.sqrt(x**2 + y_cart**2)
        theta_polar = np.arctan2(y_cart, x)

        new_x = interpolate(x, r * np.cos(theta_polar), t)
        new_y = interpolate(y_cart, r * np.sin(theta_polar), t)
        ax.plot(new_x, new_y, color='black', lw=0.8)

    # Save frame to buffer
    buf = io.BytesIO()
    plt.savefig(buf, format='png', bbox_inches='tight', pad_inches=0)
    buf.seek(0)
    frames.append(Image.open(buf).convert("RGB"))
    plt.close()

# Save as GIF
frames[0].save("grid_morph.gif", save_all=True, append_images=frames[1:], duration=80, loop=0)
print("GIF saved as grid_morph.gif at:", os.getcwd())

