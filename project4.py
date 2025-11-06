import matplotlib.pyplot as plt

def draw_polygon(vertices):
    for i in range(len(vertices)):
        x1, y1 = vertices[i]
        x2, y2 = vertices[(i + 1) % len(vertices)]
        plt.plot([x1, x2], [y1, y2], 'b-')
    plt.title("Polygon Drawing using Line Algorithm")
    plt.axis("equal")
    plt.show()

polygon_points = [(1, 1), (4, 1), (5, 3), (3, 5), (1, 3)]
draw_polygon(polygon_points)