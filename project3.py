import matplotlib.pyplot as plt

def bresenham_line(x1, y1, x2, y2):
    x_points, y_points = [], []
    dx, dy = abs(x2 - x1), abs(y2 - y1)
    p = 2 * dy - dx
    x, y = x1, y1
    step_x = 1 if x2 > x1 else -1
    step_y = 1 if y2 > y1 else -1

    for _ in range(dx):
        x_points.append(x)
        y_points.append(y)
        x += step_x
        if p >= 0:
            y += step_y
            p += 2 * (dy - dx)
        else:
            p += 2 * dy

    plt.plot(x_points, y_points, 'ro-')
    plt.title("Bresenham Line Drawing Algorithm")
    plt.show()

bresenham_line(2, 2, 10, 6)