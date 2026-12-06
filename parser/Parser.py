"""Parser and validator for Fly_in map file."""

from dataclass import dataclass
from fly_in.graph import graph
from fly_in.models import Connections, Zones, Zonestype

ZONE_PREFIXES: tuple[str, ...] = ("start_hub", "end_hub", "hub")
ZONE_KEYS: frozenset[str] = frozenset({"zone", "color", "max_drones"})
CONN_KEYS: frozenset[str] = frozenset({"max_link_capacity"})

class ParseError(Exception):
    """Invalid map file, with the line numeber of the problem."""

    def __init__(self, message: str, line_no: int | None=None) -> None:
        """Store the message and the (1-based) line number if known."""
        self.message = message
        self.line_no = line_no
        where = f"line {line_no}: " if line_no is not None else ""
        super().__init__(f"{where}{message}")
@dataclass
class ParsedMap:
    """Result of parsing a map file."""

    nb_drones: int
    graph: graph


class MapParser:
    """Turns the text of a map file into a validated ParsedMap."""

    def parse_file(self, path: str) -> ParsedMap:
        """Read and parse the file at ``path``."""
        try:
            with open(path, "r", encoding="utf-8") as handle:
                text = handle.read()
        except OSError as exc:
            raise ParseError(f"cannot read {path!r}: {exc.strerror}")
        return self.parse_text(text)
    
    def parse_text(self, text: str) -> ParsedMap:
        """Parse the content of a map file."""

        graph = Graph()
        nb_drones: int | None = None
        for line_no, raw in enumerate(text.splitlines(), start=1):
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            if nb_drones is None:
                nb_drones = self._parse_nb_drones(line, line_no)
                continue
            prefix, _, rest = line_partition(":")
            prefix = prefix.strip()
            try:
                if prefix in ZONE_PREFIXES:
                    