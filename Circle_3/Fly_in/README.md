*This project has been created as part of the 42 curriculum by slidriss.*

# Fly-in

## Description

Fly-in is a drone routing simulation system. The goal is to move a fleet of drones from a central start zone to a target end zone through a network of connected zones, in the fewest possible simulation turns.

The network is represented as a graph where each node is a zone and each edge is a connection between two zones. Zones have different types that affect movement cost and pathfinding priority:

- **normal** - standard zone, 1 turn to enter
- **priority** - preferred zone, 1 turn to enter, prioritized by pathfinding
- **restricted** - sensitive zone, 2 turns to enter
- **blocked** - inaccessible zone, drones cannot enter or pass through

Each zone and connection can have a capacity limit. Drones move simultaneously each turn, respecting all capacity constraints.

## Instructions

### Installation

```bash
make install
```

### Run

```bash
python3 main.py maps/easy_1.txt
```

To enable the colored visual output:

```bash
python3 main.py --visual maps/easy_1.txt
```

Or using make (runs easy_1 by default):

```bash
make run
```

### Debug

```bash
make debug
```

### Clean

```bash
make clean
```

### Lint

```bash
make lint
```

### Lint strict (optional)

```bash
make lint-strict
```

## Usage Example

```
$ python3 main.py maps/easy_1.txt
D1-roof1
D1-roof2 D2-roof1
D1-goal D2-roof2
D2-goal
```

Each line represents one simulation turn in the official subject format. Drones
that do not move during a turn are omitted.

## Project Structure

```
fly_in/
├── main.py
├── Makefile
├── README.md
├── requirements.txt
├── .gitignore
├── maps/
│   ├── easy_1.txt
│   ├── easy_2.txt
│   ├── easy_3.txt
│   ├── medium_1.txt
│   ├── medium_2.txt
│   ├── medium_3.txt
│   ├── hard_1.txt
│   ├── hard_2.txt
│   └── hard_3.txt
└── src/
    ├── models/
    │   ├── zone.py        # Zone and ZoneType classes
    │   ├── connection.py  # Connection class
    │   ├── drone.py       # Drone class
    │   └── graph.py       # Graph class
    ├── parser/
    │   └── map_parser.py  # Input file parser
    ├── pathfinding/
    │   ├── bfs.py         # Dijkstra algorithm
    │   └── scheduler.py   # Turn-by-turn drone scheduler
    ├── simulation/
    │   └── engine.py      # Simulation engine
    └── display/
        └── renderer.py    # Terminal renderer
```

## Algorithm

### Pathfinding - Dijkstra

The pathfinding uses **Dijkstra's algorithm** with a priority queue (`heapq`). Unlike basic BFS which counts hops, Dijkstra uses weighted costs:

- `normal` and `priority` zones: cost 1
- `restricted` zones: cost 2
- `blocked` zones: unreachable, filtered by `is_accessible()`

Priority zones are preferred as a tie-breaker when two paths have the same
movement cost. This keeps the algorithm deterministic while still respecting the
subject's weighted movement rules.

The scheduler does not send every drone blindly through the first shortest path.
It builds several candidate paths by rerunning Dijkstra with small penalties on
zones and connections that are already used by previous candidates. Drones are
then assigned to the path with the best current estimated load. This keeps the
implementation simple enough to explain during peer review while distributing
drones across forks and parallel routes.

**Complexity:** O((V + E) log V) where V is the number of zones and E the number of connections.

**Caching:** Candidate paths are computed once at the start via
`assign_paths()` and stored in each drone object. Paths are not recomputed during
the turn simulation.

### Scheduling — Turn-by-turn simulation

The `Scheduler` class manages drone movement each turn:

1. Compute zone occupancy and link occupancy at the start of each turn
2. For each drone in transit to a restricted zone, force arrival
3. For each active drone, attempt to move to the next zone in its path
4. Check zone capacity (`max_drones`) and connection capacity (`max_link_capacity`)
5. If blocked, the drone waits and is not listed for that turn

**Restricted zone handling:** When a drone moves toward a restricted zone, it spends turn 1 on the connection (shown as `D1-zonefrom-zoneto` in output) and must arrive on turn 2. It cannot wait on the connection.

**Conflict prevention:** Zone and link occupancy dictionaries are updated incrementally within each turn as drones move, ensuring no two drones exceed capacity on the same turn.

## Visual Representation

The default terminal output is the official movement format only. The optional
`--visual` flag adds a colored line after each official turn:

```
D1-roof1 D2-corridorA
  D1-roof1 D2-corridorA
```

**Color coding:**
- Each drone has a unique color (yellow, cyan, magenta, green) cycling for larger fleets
- Zone names are colored according to the `color=` metadata defined in the map file
- This makes it easy to visually track individual drones and identify zone types at a glance

## Performance Results

| Map | Drones | Score | Target | Result |
|-----|--------|-------|--------|--------|
| easy_1 (linear) | 2 | 4 turns | ≤ 6 | ✅ |
| easy_2 (fork) | 4 | 4 turns | ≤ 8 | ✅ |
| easy_3 (capacity) | 4 | 5 turns | ≤ 6 | ✅ |
| medium_1 (dead end) | 5 | 8 turns | ≤ 12 | ✅ |
| medium_2 (loop) | 6 | 6 turns | ≤ 15 | ✅ |
| medium_3 (priority) | 5 | 6 turns | ≤ 12 | ✅ |
| hard_1 (maze) | 8 | 14 turns | ≤ 30 | ✅ |
| hard_2 (capacity hell) | 12 | 8 turns | ≤ 35 | ✅ |
| hard_3 (ultimate) | 15 | 16 turns | ≤ 45 | ✅ |

## Resources

- [Dijkstra's algorithm — Wikipedia](https://en.wikipedia.org/wiki/Dijkstra%27s_algorithm)
- [Python heapq documentation](https://docs.python.org/3/library/heapq.html)
- [Python typing module](https://docs.python.org/3/library/typing.html)
- [ANSI escape codes for terminal colors](https://en.wikipedia.org/wiki/ANSI_escape_code)
- [PEP 257 — Docstring conventions](https://peps.python.org/pep-0257/)

### AI Usage

AI tools were used during this project for the following tasks:

- **Debugging:** identifying scheduler issues around restricted-zone transit,
  path assignment, and infinite-loop protection
- **Code review:** checking `flake8` and `mypy` compliance
- **Test maps:** preparing easy, medium, and hard map files
- **Explanations:** comparing BFS and Dijkstra for weighted graphs and
  documenting the restricted-zone two-turn mechanic

All generated code was reviewed, understood, and tested before being included in the project. The core architecture, class design, and algorithmic choices were developed and validated independently.
