from src.models.graph import Graph
from src.models.zone import Zone, ZoneType
from src.models.connection import Connection

VALID_ZONE_TYPES = {"normal", "blocked", "restricted", "priority"}


def stop_with_error(line_num: int | None, message: str) -> None:
    """Stop parsing with a clear English error message."""
    if line_num is None:
        raise SystemExit(f"Error: {message}")
    raise SystemExit(f"Error line {line_num}: {message}")


def parse_metadata(line: str) -> dict[str, str]:
    """Parse the optional metadata block from a map line."""
    metadata: dict[str, str] = {}
    has_open = "[" in line
    has_close = "]" in line
    if not has_open and not has_close:
        return metadata
    if not has_open or not has_close or line.index("[") > line.index("]"):
        raise ValueError("invalid metadata block")
    if line[line.index("]") + 1:].strip():
        raise ValueError("unexpected text after metadata block")

    raw = line[line.index("[") + 1:line.index("]")].strip()
    if not raw:
        raise ValueError("empty metadata block")
    for item in raw.split():
        if "=" not in item:
            raise ValueError(f"invalid metadata item '{item}'")
        key, value = item.split("=", 1)
        if not key or not value or " " in value:
            raise ValueError(f"invalid metadata item '{item}'")
        metadata[key] = value
    return metadata


def parse_zone_metadata(
    metadata: dict[str, str],
    zone: Zone,
    line_num: int,
) -> None:
    """Apply metadata values to a zone."""
    allowed = {"zone", "color", "max_drones"}
    for key in metadata:
        if key not in allowed:
            stop_with_error(line_num, f"unknown zone metadata '{key}'")
    if "zone" in metadata:
        if metadata["zone"] not in VALID_ZONE_TYPES:
            zone_type = metadata["zone"]
            stop_with_error(line_num, f"invalid zone type '{zone_type}'")
        zone.zone_type = ZoneType(metadata["zone"])
    if "color" in metadata:
        zone.color = metadata["color"]
    if "max_drones" in metadata:
        max_drones = metadata["max_drones"]
        if not max_drones.isdigit() or int(max_drones) < 1:
            stop_with_error(line_num, "max_drones must be a positive integer")
        zone.max_drones = int(max_drones)


def strip_metadata(line: str) -> str:
    """Return the part of a line before metadata."""
    if "[" not in line:
        return line
    return line[:line.index("[")].strip()


def parse_zone_parts(line: str, line_num: int) -> tuple[str, int, int]:
    """Parse a zone definition body into name and coordinates."""
    body = strip_metadata(line).split(":", 1)[1].strip()
    parts = body.split()
    if len(parts) != 3:
        stop_with_error(
            line_num,
            "zone definition must contain a name and two coordinates",
        )
    name = parts[0]
    if "-" in name:
        stop_with_error(line_num, "zone names cannot contain dashes")
    try:
        return name, int(parts[1]), int(parts[2])
    except ValueError:
        raise SystemExit(
            f"Error line {line_num}: zone coordinates must be integers",
        )


def parse_file(filename: str) -> Graph:
    """Parse a map file and return a complete graph."""
    zones: dict[str, Zone] = {}
    connections: list[Connection] = []
    start: Zone | None = None
    end: Zone | None = None
    nb_drones: int = 0
    start_count: int = 0
    end_count: int = 0

    try:
        with open(filename) as f:
            lines = f.readlines()
    except OSError as exc:
        stop_with_error(None, f"cannot read '{filename}': {exc}")

    first_content_seen = False

    for line_num, raw in enumerate(lines, 1):
        line = raw.strip()

        if not line or line.startswith("#"):
            continue
        if not first_content_seen:
            first_content_seen = True
            if not line.startswith("nb_drones:"):
                stop_with_error(
                    line_num,
                    "the first instruction must define nb_drones",
                )

        try:
            if line.startswith("nb_drones:"):
                if nb_drones != 0:
                    stop_with_error(
                        line_num,
                        "nb_drones is defined more than once",
                    )
                value = strip_metadata(line).split(":", 1)[1].strip()
                if not value.isdigit() or int(value) < 1:
                    stop_with_error(
                        line_num,
                        "nb_drones must be a positive integer",
                    )
                nb_drones = int(value)

            elif line.startswith("start_hub:"):
                start_count += 1
                if start_count > 1:
                    stop_with_error(line_num, "multiple start_hub definitions")
                name, x, y = parse_zone_parts(line, line_num)
                if name in zones:
                    stop_with_error(line_num, f"duplicate zone name '{name}'")
                start = Zone(name, x, y)
                parse_zone_metadata(parse_metadata(line), start, line_num)
                zones[name] = start

            elif line.startswith("end_hub:"):
                end_count += 1
                if end_count > 1:
                    stop_with_error(line_num, "multiple end_hub definitions")
                name, x, y = parse_zone_parts(line, line_num)
                if name in zones:
                    stop_with_error(line_num, f"duplicate zone name '{name}'")
                end = Zone(name, x, y)
                parse_zone_metadata(parse_metadata(line), end, line_num)
                zones[name] = end

            elif line.startswith("hub:"):
                name, x, y = parse_zone_parts(line, line_num)
                if name in zones:
                    stop_with_error(line_num, f"duplicate zone name '{name}'")
                zone = Zone(name, x, y)
                parse_zone_metadata(parse_metadata(line), zone, line_num)
                zones[name] = zone

            elif line.startswith("connection:"):
                body = strip_metadata(line).split(":", 1)[1].strip()
                parts = body.split()
                if len(parts) != 1 or parts[0].count("-") != 1:
                    stop_with_error(line_num, "invalid connection format")
                zone1_name, zone2_name = parts[0].split("-", 1)
                if zone1_name not in zones:
                    stop_with_error(line_num, f"unknown zone '{zone1_name}'")
                if zone2_name not in zones:
                    stop_with_error(line_num, f"unknown zone '{zone2_name}'")
                if zone1_name == zone2_name:
                    stop_with_error(
                        line_num,
                        "a connection cannot link a zone to itself",
                    )
                zone1 = zones[zone1_name]
                zone2 = zones[zone2_name]

                for existing in connections:
                    duplicate = (
                        existing.zone1 == zone1 and existing.zone2 == zone2
                    ) or (
                        existing.zone1 == zone2 and existing.zone2 == zone1
                    )
                    if duplicate:
                        name = f"{zone1_name}-{zone2_name}"
                        stop_with_error(
                            line_num,
                            f"duplicate connection '{name}'",
                        )

                connection = Connection(zone1, zone2)
                metadata = parse_metadata(line)
                allowed = {"max_link_capacity"}
                for key in metadata:
                    if key not in allowed:
                        stop_with_error(
                            line_num,
                            f"unknown connection metadata '{key}'",
                        )
                if "max_link_capacity" in metadata:
                    cap = metadata["max_link_capacity"]
                    if not cap.isdigit() or int(cap) < 1:
                        stop_with_error(
                            line_num,
                            "max_link_capacity must be a positive integer",
                        )
                    connection.max_link_capacity = int(cap)
                connections.append(connection)

            else:
                stop_with_error(line_num, f"unknown instruction '{line}'")

        except (ValueError, IndexError) as e:
            stop_with_error(line_num, str(e))

    if nb_drones == 0:
        raise SystemExit("Error: missing or invalid nb_drones")
    if start is None:
        raise SystemExit("Error: missing start_hub")
    if end is None:
        raise SystemExit("Error: missing end_hub")

    return Graph(zones, connections, start, end, nb_drones)
