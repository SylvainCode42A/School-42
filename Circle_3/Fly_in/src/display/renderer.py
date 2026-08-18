from src.models.graph import Graph


class Renderer:
    """Terminal renderer for official and visual simulation output."""

    COLORS = {
        "red":     "\033[31m",
        "green":   "\033[32m",
        "yellow":  "\033[33m",
        "blue":    "\033[34m",
        "magenta": "\033[35m",
        "cyan":    "\033[36m",
        "reset":   "\033[0m",
    }

    DRONE_COLORS = [
        "\033[33m",  # yellow
        "\033[36m",  # cyan
        "\033[35m",  # magenta
        "\033[32m",  # green
    ]

    def __init__(self, graph: Graph, visual: bool = False) -> None:
        """Initialize the renderer."""
        self.graph = graph
        self.visual = visual

    def colorize(self, text: str, color: str) -> str:
        """Wrap text with an ANSI color."""
        return f"{color}{text}{self.COLORS['reset']}"

    def render_turn(self, movements: list[str]) -> None:
        """Print one turn in the required output format."""
        print(' '.join(movements))
        if not self.visual:
            return

        colored: list[str] = []
        for movement in movements:
            drone_id, zone_name = movement.split("-", 1)
            drone_num = int(drone_id[1:]) - 1
            drone_color = self.DRONE_COLORS[drone_num % len(self.DRONE_COLORS)]
            zone = self.graph.zones.get(zone_name)
            zone_color = self.COLORS["reset"]
            if zone and zone.color and zone.color in self.COLORS:
                zone_color = self.COLORS[zone.color]
            colored_move = (
                self.colorize(drone_id, drone_color)
                + "-"
                + self.colorize(zone_name, zone_color)
            )
            colored.append(colored_move)
        print(f"  {' '.join(colored)}")

    def render(self, results: list[list[str]]) -> None:
        """Print the full simulation."""
        for movements in results:
            if movements:
                self.render_turn(movements)
