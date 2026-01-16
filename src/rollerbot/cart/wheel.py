"""
This is the wheel for the robot's internal "cart".
"""

import sys
from typing import NamedTuple, Optional
import cadquery as cq


class Dims(NamedTuple):
    """
    Dimensions for the robot cart's wheels.

    All dimensions in mm.
    """

    width = 10.0
    """The width of the wheel (dimension parallel to the axis of rotation)."""
    diameter = 75.0
    """The wheel's diameter."""


def wheel(dims: Dims) -> cq.Workplane:
    """
    Create a wheel for the robot internal cart from the given dimensions.
    """
    return (
        cq.Workplane("right")
            .circle(dims.diameter/2)
            .extrude(dims.width)
    )


def main() -> Optional[int]:
    (_, filepath) = sys.argv
    wheel(Dims()).export(filepath)


if __name__ == "__main__":
    sys.exit(main())
