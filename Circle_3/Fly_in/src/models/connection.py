from .zone import Zone


class Connection:
    """A bidirectional connection between two zones."""

    def __init__(
        self,
        zone1: Zone,
        zone2: Zone,
        max_link_capacity: int = 1
    ) -> None:
        """Initialize a connection."""
        self.zone1 = zone1
        self.zone2 = zone2
        self.max_link_capacity = max_link_capacity

    def get_other(self, zone: Zone) -> Zone:
        """Return the opposite end of the connection."""
        if zone == self.zone1:
            return self.zone2
        return self.zone1

    def __repr__(self) -> str:
        """Return a readable representation of the connection."""
        return (
            f"Connection({self.zone1.name}-{self.zone2.name}, "
            f"cap={self.max_link_capacity})"
        )
