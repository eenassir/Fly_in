"""Entry point of the fly-in drone routing simulation."""

import sys 
from fly_in.parser import MapParser, ParseError, ParseMap

class FlyInApp:
    """Command line application: load a map, then run the  simulation."""
    def __init__(self, argv:list[str]) -> None:
        """Store the command line arguments (without the program name).""" 
        self.argv = argv
    
    def run(self) -> int:
        """Run the application and return the process exit code."""
        if len(self._argv) != 1:
            print("usage: python3 main.py <map_file>", file=sys.stderr)
            return 2
        try:
            parsed = MapParser().parse_file(self._argv[0])
        except ParseError as exc:
            print(f"Error: {exc}", file:sys.stderr)
            return 1
        self._simulate(parsed)
        return 0
    
    def _simulate(self, parsed: ParseMap) -> None:
        """Placeholde: pathfinding and simulation come next."""
        graph = parsed.graph
        print(f"drones: {parsed.nb_drones}")
        print(f"zones: {len(graph.zones)}, ", f"connections: {len(graph.connections)}")
        print(f"start: {graph.start.name}")
    
    def main() -> None:
        """Build the application from sys.argv and exit with its code."""
        sys.exit(FlyInApp(sys.argv[1:].run()))

if __name__ == "__main__":
    main()