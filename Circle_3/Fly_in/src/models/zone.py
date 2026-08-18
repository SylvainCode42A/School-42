from enum import Enum
from typing import Optional


class ZoneType(Enum):
    """Available zone types."""
    NORMAL = "normal"
    BLOCKED = "blocked"
    RESTRICTED = "restricted"
    PRIORITY = "priority"


class Zone:
    """A zone in the drone network.

    Attributes:
        name: Unique zone name.
        x: X coordinate.
        y: Y coordinate.
        zone_type: Zone type.
        color: Optional display color.
        max_drones: Maximum number of drones allowed at the same time.
    """
    def __init__(
        self,
        name: str,
        x: int,
        y: int,
        zone_type: ZoneType = ZoneType.NORMAL,
        color: Optional[str] = None,
        max_drones: int = 1,
    ) -> None:
        """Initialize a zone."""
        self.name = name
        self.x = x
        self.y = y
        self.zone_type = zone_type
        self.color = color
        self.max_drones = max_drones

    def movement_cost(self) -> int:
        """Return the number of turns required to enter this zone."""
        if self.zone_type == ZoneType.RESTRICTED:
            return 2
        return 1

    def is_accessible(self) -> bool:
        """Return True when drones may enter or cross this zone."""
        return self.zone_type != ZoneType.BLOCKED

    def __repr__(self) -> str:
        """Return a readable representation of the zone."""
        return (
            f"Zone({self.name}, {self.zone_type.value}, "
            f"max={self.max_drones})"
        )
