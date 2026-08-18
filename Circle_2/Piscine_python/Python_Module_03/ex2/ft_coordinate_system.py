import math


def parsing(value: str, x2: int, y2: int, z2: int) -> None:
    try:
        x_str, y_str, z_str = value.split(",")
        position_value = (int(x_str), int(y_str), int(z_str))
        print(f"Parsing coordinates: {value}")
        print(f"Parsed position: {position_value}")

        distance2 = math.sqrt(
            (x2 - int(x_str))**2 +
            (y2 - int(y_str))**2 +
            (z2 - int(z_str))**2)
        print(f"Distance between ({x2}, {y2}, {z2}) and ({x_str}, "
              f"{y_str}, {z_str}): {distance2:.2f}\n")

    except ValueError as e:
        print("Parsing invalid coordinates:", value)
        print("Error details - Args:", e.args)


if __name__ == "__main__":
    print("=== Game Coordinate System ===\n")

    player = (10, 20, 5)
    x1, y1, z1 = player
    print(f"Position created: ({x1}, {y1}, {z1})")

    coordonnee = (0, 0, 0)
    x2, y2, z2 = coordonnee
    distance1 = math.sqrt(
        (x2 - x1)**2 +
        (y2 - y1)**2 +
        (z2 - z1)**2
    )
    print(f"Distance between ({x2}, {y2}, {z2}) and "
          f"({x1}, {y1}, {z1}): {distance1:.2f}\n")

    value = "3,4,5"
    parsing(value, x2, y2, z2)

    print("Unpacking demonstration:")
    print(f"Player at x={x1}, y={y1}, z={z1}")
    print(f"Coordinates: X={x1}, Y={y1}, Z={z1}")
