import sys
from src.parser.map_parser import parse_file
from src.simulation.engine import Engine
from src.display.renderer import Renderer


def parse_args(argv: list[str]) -> tuple[str, bool]:
    """Parse command-line arguments."""
    visual = False
    args = argv[1:]

    if "--visual" in args:
        visual = True
        args.remove("--visual")

    if len(args) != 1:
        print("Usage: python3 main.py [--visual] <map_file>")
        sys.exit(1)

    return args[0], visual


def main() -> None:
    """Run the Fly-in simulation."""
    map_file, visual = parse_args(sys.argv)
    graph = parse_file(map_file)
    engine = Engine(graph)
    engine.setup()
    results = engine.run()

    renderer = Renderer(graph, visual=visual)
    renderer.render(results)


if __name__ == "__main__":
    main()
