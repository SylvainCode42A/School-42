from src.models.graph import Graph
from src.models.drone import Drone
from src.pathfinding.scheduler import Scheduler


class Engine:
    """Run the complete drone simulation."""

    def __init__(self, graph: Graph) -> None:
        """Initialize the engine."""
        self.graph = graph
        self.drones: list[Drone] = []
        self.scheduler: Scheduler | None = None

    def setup(self) -> None:
        """Create drones and initialize the scheduler."""
        for i in range(self.graph.nb_drones):
            drone = Drone(i + 1, self.graph.start)
            self.drones.append(drone)
        self.scheduler = Scheduler(self.graph, self.drones)

    def run(self) -> list[list[str]]:
        """Run the simulation and return all turns."""
        if self.scheduler is None:
            raise RuntimeError("setup() must be called before run()")

        movements: list[list[str]] = []
        self.scheduler.assign_paths()

        max_turns = max(
            1000,
            self.graph.nb_drones * max(1, len(self.graph.zones)) * 10,
        )
        while not self.scheduler.is_done():
            if len(movements) > max_turns:
                raise SystemExit("Error: simulation blocked or map is invalid")
            movement = self.scheduler.step()
            movements.append(movement)

        return movements
