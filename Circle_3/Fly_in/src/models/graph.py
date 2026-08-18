from .zone import Zone
from .connection import Connection


class Graph:
    """Graph containing zones, connections, and simulation endpoints."""

    def __init__(
        self,
        zones: dict[str, Zone],
        connections: list[Connection],
        start: Zone,
        end: Zone,
        nb_drones: int,
    ) -> None:
        """Initialize the graph."""
        self.zones = zones
        self.connections = connections
        self.start = start
        self.end = end
        self.nb_drones = nb_drones

    def get_neighbors(self, zone: Zone) -> list[Zone]:
        """Return accessible neighbor zones."""
        neighbors: list[Zone] = []
        for connection in self.connections:
            if connection.zone1 == zone or connection.zone2 == zone:
                other = connection.get_other(zone)
                if other.is_accessible():
                    neighbors.append(other)
        return neighbors

    def get_connection(self, zone1: Zone, zone2: Zone) -> Connection | None:
        """Return the connection linking two zones, if it exists."""
        for connection in self.connections:
            if (
                (connection.zone1 == zone1 and connection.zone2 == zone2)
                or (connection.zone1 == zone2 and connection.zone2 == zone1)
            ):
                return connection
        return None

    def add_zone(self, zone: Zone) -> None:
        """Add a zone to the graph."""
        self.zones[zone.name] = zone

    def add_connection(self, connection: Connection) -> None:
        """Add a connection to the graph."""
        self.connections.append(connection)
