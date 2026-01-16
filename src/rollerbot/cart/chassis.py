"""
This is the chassis for the robot's internal "cart".
"""

import sys
from typing import NamedTuple, Optional
import cadquery as cq
from numpy import arctan2, hypot, rad2deg

from .. import shell


class Dims(NamedTuple):
    """
    Dimensions for the robot cart's chassis.

    All dimensions in mm.
    """

    width = 200.0
    """The width of the top surface of the chassis."""

    height = 70.0
    """
    The height of the chassis, measured from the bottom of the sphere cap
    (parallel to the flat top surface) to the flat top surface.
    """

    clearance = 3.0
    """
    The clearance between the bottom of the chassis and the inner surface of
    the shell.
    """


def chassis(shell_dims: shell.Dims, dims: Dims) -> cq.Workplane:
    """
    Create a wheel for the robot internal cart from the given dimensions.
    """
    # The chassis is made from a half-sphere with a cut to shape it as a sort of
    # "sphere cap" with its sides cut off.

    chassis_radius = shell_dims.radius - dims.clearance

    # Create the half-sphere first.
    chassis = (
        cq.Workplane("front")
        .line(chassis_radius, 0.0)
        .radiusArc((0.0, -chassis_radius), chassis_radius)
        .lineTo(0.0, 0.0)
        .close()
        .revolve(360.0, (0.0, 0.0), (0.0, 1.0))
    )

    # The distance from the origin (flat face of the half-sphere) to the flat,
    # top surface of the chassis.
    origin_to_top_surf = chassis_radius - dims.height
    half_width = dims.width/2

    # Draw and cut out he excess of the half-sphere to leave behind the chassis.
    chassis = (
        chassis.workplane()
        .move(0.0, -origin_to_top_surf)
        .line(half_width, 0.0)
        .polarLine(
            chassis_radius - hypot(origin_to_top_surf, half_width),
            -rad2deg(arctan2(origin_to_top_surf, half_width)),
        )
        .radiusArc((chassis_radius, 0), -chassis_radius)
        .lineTo(0.0, 0.0)
        .mirrorY()
        .cutThruAll()
    )

    return chassis


def main() -> Optional[int]:
    (_, filepath) = sys.argv
    chassis(shell.Dims(), Dims()).export(filepath)


if __name__ == "__main__":
    sys.exit(main())
