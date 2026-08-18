from typing import Optional
from .zone import Zone


class Drone:
    """A drone moving through the graph."""

    def __init__(self, drone_id: int, start: Zone) -> None:
        """Initialize a drone at the start zone."""
        self.drone_id = drone_id
        self.pos = start
        self.path: list[Zone] = []
        self.turns_in_transit: int = 0
        self.transit_destination: Optional[Zone] = None
        self.delivered: bool = False

    def is_in_transit(self) -> bool:
        """Return True when the drone is crossing toward a restricted zone."""
        return self.turns_in_transit > 0

    def __repr__(self) -> str:
        """Return a readable representation of the drone."""
        return f"D{self.drone_id}@{self.pos.name}"
