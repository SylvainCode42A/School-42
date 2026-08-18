import heapq
from src.models.graph import Graph
from src.models.zone import Zone
from src.models.zone import ZoneType


EdgeKey = tuple[str, str]


def edge_key(zone1: Zone, zone2: Zone) -> EdgeKey:
    """Return a stable key for a bidirectional edge."""
    names = sorted((zone1.name, zone2.name))
    return (names[0], names[1])


def priority_bias(zone: Zone) -> int:
    """Return a tie-breaker value that favors priority zones."""
    if zone.zone_type == ZoneType.PRIORITY:
        return 0
    return 1


def path_cost(path: list[Zone]) -> int:
    """Return the weighted movement cost of a path."""
    return sum(zone.movement_cost() for zone in path[1:])


def dijkstra(
    graph: Graph,
    start: Zone,
    end: Zone,
    zone_penalties: dict[str, int] | None = None,
    edge_penalties: dict[EdgeKey, int] | None = None,
) -> list[Zone]:
    """Find the lowest-cost path between start and end."""
    zone_penalties = zone_penalties or {}
    edge_penalties = edge_penalties or {}

    counter = 0
    heap: list[tuple[int, int, int, Zone]] = [(0, 0, counter, start)]

    costs: dict[Zone, int] = {start: 0}
    biases: dict[Zone, int] = {start: 0}
    parents: dict[Zone, Zone | None] = {start: None}

    while heap:
        current_cost, current_bias, _, current_zone = heapq.heappop(heap)
        if current_cost > costs[current_zone]:
            continue
        if (
            current_cost == costs[current_zone]
            and current_bias > biases[current_zone]
        ):
            continue

        if current_zone == end:
            break

        for neighbor in graph.get_neighbors(current_zone):
            new_cost = (
                current_cost
                + neighbor.movement_cost()
                + zone_penalties.get(neighbor.name, 0)
                + edge_penalties.get(edge_key(current_zone, neighbor), 0)
            )
            new_bias = current_bias + priority_bias(neighbor)

            if (
                neighbor not in costs
                or new_cost < costs[neighbor]
                or (
                    new_cost == costs[neighbor]
                    and new_bias < biases[neighbor]
                )
            ):
                costs[neighbor] = new_cost
                biases[neighbor] = new_bias
                parents[neighbor] = current_zone
                counter += 1
                heapq.heappush(heap, (new_cost, new_bias, counter, neighbor))

    path: list[Zone] = []
    current: Zone | None = end
    while current is not None:
        path.append(current)
        current = parents.get(current)

    path.reverse()

    if not path or path[0] != start:
        return []

    return path


def find_candidate_paths(graph: Graph, limit: int) -> list[list[Zone]]:
    """Build a small set of useful paths while encouraging path diversity."""
    candidates: list[list[Zone]] = []
    seen: set[tuple[str, ...]] = set()
    zone_penalties: dict[str, int] = {}
    edge_penalties: dict[EdgeKey, int] = {}

    for _ in range(max(1, limit)):
        path = dijkstra(
            graph,
            graph.start,
            graph.end,
            zone_penalties,
            edge_penalties,
        )
        key = tuple(zone.name for zone in path)
        if not path or key in seen:
            break
        candidates.append(path)
        seen.add(key)

        for index, zone in enumerate(path[1:-1], 1):
            zone_penalties[zone.name] = zone_penalties.get(zone.name, 0) + 2
            edge = edge_key(path[index - 1], zone)
            edge_penalties[edge] = edge_penalties.get(edge, 0) + 2

    if not candidates:
        path = dijkstra(graph, graph.start, graph.end)
        if path:
            candidates.append(path)
    return candidates
