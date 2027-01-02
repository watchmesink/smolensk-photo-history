"""Check the horizontal alignment in B06-070 without retrieving images."""
from math import atan, atan2, degrees, tan

# Metres east and north of 54.79 N, 32.05 E.
CATHEDRAL = (282, -136)
BELL_TOWER = (238, -145)
OPENING = (4, 70)
# Horizontal positions measured on the upper print in a 541 px reference crop.
U_CATHEDRAL, U_TOWER = 194, 252


def project(x, y):
    def bearing(east, north):
        return atan2(east - x, north - y)

    center = bearing(*CATHEDRAL)
    scale = (U_TOWER - U_CATHEDRAL) / tan(bearing(*BELL_TOWER) - center)
    edge = U_CATHEDRAL + scale * tan(bearing(*OPENING) - center)
    direction = degrees(center + atan((270 - U_CATHEDRAL) / scale))
    return edge, direction


if __name__ == "__main__":
    for name, x, y in (
        ("Pyatnitsky", -190, 167),
        ("Pyatnitsky south", -182, 161),
        ("Pyatnitsky north", -202, 172),
        ("Iron", 0, 174),
    ):
        edge, direction = project(x, y)
        print(f"{name:20} edge {edge:6.1f} px   bearing {direction:5.1f} degrees")
