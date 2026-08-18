from src.models.graph import Graph
from src.models.drone import Drone
from src.models.zone import Zone, ZoneType
from src.pathfinding.bfs import find_candidate_paths, path_cost


class Scheduler:
    """Assign drone paths and resolve turn-by-turn movement conflicts."""

    def __init__(self, graph: Graph, drones: list[Drone]) -> None:
        self.graph = graph
        self.drones = drones

    def assign_paths(self) -> None:
        """Compute and assign paths across alternatives."""
        candidate_count = max(
            1,
            min(len(self.graph.connections), self.graph.nb_drones),
        )
        paths = find_candidate_paths(self.graph, candidate_count)
        if not paths:
            raise SystemExit("Error: no valid path from start_hub to end_hub")

        assigned_counts = [0 for _ in paths]
        for drone in self.drones:
            best_index = min(
                range(len(paths)),
                key=lambda index: (
                    path_cost(paths[index]) + assigned_counts[index]
                ),
            )
            drone.path = paths[best_index].copy()
            assigned_counts[best_index] += 1

    def get_zone_occupancy(self) -> dict[Zone, int]:
        """Return the number of drones currently occupying each zone."""
        occupancy: dict[Zone, int] = {}
        for drone in self.drones:
            if not drone.is_in_transit():
                occupancy[drone.pos] = occupancy.get(drone.pos, 0) + 1
        return occupancy

    def get_link_occupancy(self) -> dict[tuple[Zone, Zone], int]:
        """Return the number of drones currently using each connection."""
        link_occ: dict[tuple[Zone, Zone], int] = {}
        for drone in self.drones:
            if (
                drone.is_in_transit()
                and drone.transit_destination is not None
            ):
                key = (drone.pos, drone.transit_destination)
                link_occ[key] = link_occ.get(key, 0) + 1
        return link_occ

    def can_move_to(self, zone: Zone, occupancy: dict[Zone, int]) -> bool:
        """Return True when a zone can accept one more drone."""
        if zone == self.graph.start or zone == self.graph.end:
            return True
        return occupancy.get(zone, 0) < zone.max_drones

    def can_use_link(
        self,
        zone1: Zone,
        zone2: Zone,
        link_occ: dict[tuple[Zone, Zone], int]
    ) -> bool:
        """Return True when a connection can accept one more drone."""
        conn = self.graph.get_connection(zone1, zone2)
        if conn is None:
            return False
        key1 = (zone1, zone2)
        key2 = (zone2, zone1)
        current = link_occ.get(key1, 0) + link_occ.get(key2, 0)
        return current < conn.max_link_capacity

    def get_connection_name(self, zone1: Zone, zone2: Zone) -> str:
        """Return the connection name used in restricted movement output."""
        return f"{zone1.name}-{zone2.name}"

    def step(self) -> list[str]:
        """Run one simulation turn and return formatted drone movements."""
        movements: list[str] = []
        occupancy = self.get_zone_occupancy()
        link_occ = self.get_link_occupancy()

        for drone in self.drones:
            if drone.delivered:
                continue

            if drone.is_in_transit():
                drone.turns_in_transit -= 1
                if drone.turns_in_transit == 0:
                    dest = drone.transit_destination
                    if dest is None:
                        raise RuntimeError(
                            "drone in transit without destination",
                        )
                    drone.pos = dest
                    drone.transit_destination = None
                    if len(drone.path) > 0:
                        drone.path.pop(0)
                    occupancy[drone.pos] = occupancy.get(drone.pos, 0) + 1
                    movements.append(f"D{drone.drone_id}-{drone.pos.name}")
                    if drone.pos == self.graph.end:
                        drone.delivered = True
                continue

            if len(drone.path) < 2:
                continue

            next_zone = drone.path[1]

            if next_zone.zone_type == ZoneType.RESTRICTED:
                if (
                    self.can_move_to(next_zone, occupancy)
                    and self.can_use_link(drone.pos, next_zone, link_occ)
                ):
                    conn_name = self.get_connection_name(drone.pos, next_zone)
                    drone.transit_destination = next_zone
                    drone.turns_in_transit = 1
                    occupancy[drone.pos] = occupancy.get(drone.pos, 0) - 1
                    occupancy[next_zone] = occupancy.get(next_zone, 0) + 1
                    link_key = (drone.pos, next_zone)
                    link_occ[link_key] = link_occ.get(link_key, 0) + 1
                    movements.append(f"D{drone.drone_id}-{conn_name}")
            else:
                if (self.can_move_to(next_zone, occupancy) and
                        self.can_use_link(drone.pos, next_zone, link_occ)):
                    occupancy[drone.pos] = occupancy.get(drone.pos, 0) - 1
                    occupancy[next_zone] = occupancy.get(next_zone, 0) + 1
                    link_key = (drone.pos, next_zone)
                    link_occ[link_key] = link_occ.get(link_key, 0) + 1
                    drone.pos = next_zone
                    drone.path.pop(0)
                    movements.append(f"D{drone.drone_id}-{next_zone.name}")
                    if drone.pos == self.graph.end:
                        drone.delivered = True

        return movements

    def is_done(self) -> bool:
        """Return True when every drone reached the end zone."""
        return all(drone.delivered for drone in self.drones)
