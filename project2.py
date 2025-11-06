import matplotlib.pyplot as plt

def dda_line(x1, y1, x2, y2):
    x, y = x1, y1
    dx, dy = x2 - x1, y2 - y1
    steps = int(max(abs(dx), abs(dy)))
    Xinc, Yinc = dx / steps, dy / steps

    x_points, y_points = [], []
    for _ in range(steps + 1):
        x_points.append(round(x))
        y_points.append(round(y))
        x += Xinc
        y += Yinc

    plt.plot(x_points, y_points, 'bo-')
    plt.title("DDA Line Drawing Algorithm")
    plt.show()

dda_line(2, 2, 10, 6)