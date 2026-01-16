"""
This is the robot's shell.
"""

import sys
from typing import NamedTuple, Optional

import cadquery as cq


class Dims(NamedTuple):
    """
    Dimensions for the robot's shell.

    All dimensions in mm.
    """

    radius = 500.0
    """The inside radius of the robot shell."""

    thickness = 20.0
    """The thickness of the robot shell. This is "added on" to the radius."""


def shell(dims: Dims) -> cq.Workplane:
    """
    Create a shell for the robot from the given dimensions.
    """

    shell = (
        cq.Workplane("front")
        .sphere(dims.radius)
        .shell(dims.thickness)
    )

    return shell


def main() -> Optional[int]:
    (_, filepath) = sys.argv
    shell(Dims()).export(filepath)


if __name__ == "__main__":
    sys.exit(main())
