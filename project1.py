import matplotlib.pyplot as plt
import numpy as np

# Define a square
square = np.array([[1, 1], [1, 3], [3, 3], [3, 1], [1, 1]])

def transform(points, matrix):
    return np.dot(points, matrix[:2, :2].T) + matrix[:2, 2]

# Translation
Tx, Ty = 2, 1
translation_matrix = np.array([[1, 0, Tx], [0, 1, Ty], [0, 0, 1]])
translated = transform(square, translation_matrix)

# Rotation (about origin)
theta = np.radians(45)
rotation_matrix = np.array([[np.cos(theta), -np.sin(theta), 0],
                            [np.sin(theta), np.cos(theta), 0],
                            [0, 0, 1]])
rotated = transform(square, rotation_matrix)

# Scaling
Sx, Sy = 1.5, 1.5
scaling_matrix = np.array([[Sx, 0, 0], [0, Sy, 0], [0, 0, 1]])
scaled = transform(square, scaling_matrix)

plt.plot(square[:, 0], square[:, 1], 'b', label="Original")
plt.plot(translated[:, 0], translated[:, 1], 'g', label="Translated")
plt.plot(rotated[:, 0], rotated[:, 1], 'r', label="Rotated")
plt.plot(scaled[:, 0], scaled[:, 1], 'm', label="Scaled")
plt.legend()
plt.title("2D Transformations: Translation, Rotation, Scaling")
plt.axis("equal")
plt.show()