import math
import matplotlib.pyplot as plt


def draw_tree(ax, x, y, length, angle, level):
    if level == 0:
        return
    x2 = x + length * math.cos(angle)
    y2 = y + length * math.sin(angle)
    ax.plot([x, x2], [y, y2])

    new_len = length * 0.7
    draw_tree(ax, x2, y2, new_len, angle + math.radians(30), level - 1)
    draw_tree(ax, x2, y2, new_len, angle - math.radians(30), level - 1)


def main():
    level = int(input("Enter recursion level (e.g. 8): ").strip())
    fig, ax = plt.subplots(figsize=(8, 6))
    ax.set_aspect("equal")
    ax.axis("off")
    draw_tree(ax, x=0.0, y=0.0, length=1.0, angle=math.radians(90), level=level)
    plt.show()


if __name__ == "__main__":
    main()
