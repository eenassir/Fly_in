# FLY_IN

_This project has been created as part of the 42 curriculum by eenassir._

## Description

FLY_IN is a Python drone-routing simulation that parses a map description, validates it, constructs a graph, and provides the foundation for routing drones from a start hub to an end hub.

The project represents zones and connections as graph entities. Each zone may define a type, color, and maximum number of drones, while each connection may define its capacity. The parser transforms a text map into structured data that can be used by routing and simulation components.

The project is being developed in stages. Map parsing and the command-line entry point are implemented, while route selection and the complete simulation algorithm are planned for future development.

## Project Goals

- Read and validate a structured map file.
- Represent zones, connections, capacities, and drone data as graph objects.
- Select valid routes from the start hub to the end hub.
- Coordinate multiple drones while respecting zone and connection limits.
- Present simulation results clearly in the terminal.
- Provide maintainable Python code with static and lint checks.

## Instructions

### Requirements

- Python 3.10 or newer
- GNU Make
- `pip`
- `flake8` and `mypy` for development checks

### Installation

Clone the repository and enter it:

```bash
git clone https://github.com/eenassir/Fly_in.git
cd Fly_in
```

Install the development tools:

```bash
make install
```

### Running the Program

Run FLY_IN through Make:

```bash
make run MAP=maps/example.txt
```

The Makefile uses `main.py` and the selected map file:

```bash
python3 main.py maps/example.txt
```

If no map is supplied, the default target value is `maps/example.txt`:

```bash
make run
```

To start the Python debugger:

```bash
make debug MAP=maps/example.txt
```

To remove generated cache files:

```bash
make clean
```

### Development Checks

Run the standard lint and type checks:

```bash
make lint
```

Run strict static type checking:

```bash
make lint-strict
```

## Map Format

A map file should contain the number of drones on its first parsed line, followed by zone and connection declarations. Blank lines and lines beginning with `#` are ignored.

An example input can be written as:

```text
# Number of drones
3

# Zones
start_hub:A:black:2
hub:B:red:2
end_hub:C:white:3

# Connection
start_hub-hub:2
hub-end_hub:2
```

The parser validates the input and reports errors with the corresponding line number. The exact declarations should follow the syntax implemented in `parser/Parser.py`.

## Example Input and Output

### Input

```text
2
start_hub:A:1
hub:B:2
end_hub:C:1
A-B:1
B-C:1
```

### Current Program Output

After parsing the example, the current command-line application reports a summary of the loaded graph:

```text
drones: 2
zones: 3, connections: 2
start: A
```

The exact route and simulation output will be added when the pathfinding and simulation stages are implemented.

## Algorithm Choices and Implementation Strategy

The implementation is organized around a graph-based design:

1. **Parsing:** `MapParser` reads the input file, removes comments and blank lines, identifies the drone count, and validates zone and connection declarations.
2. **Validation:** Parsing errors are collected as `ParseError` exceptions containing a useful message and, when available, the source line number.
3. **Graph construction:** Zones become graph vertices and connections become edges. Connection capacity and zone limits are retained as graph constraints.
4. **Route search:** The planned routing stage should use breadth-first search or Dijkstra-based logic, depending on whether connections are unweighted or capacity-weighted.
5. **Simulation:** Drones should be assigned to valid routes while respecting the capacity of zones and connections.
6. **Output:** The application should report routes and simulation progress in a predictable, readable format.

Breadth-first search is suitable for finding the shortest number of graph transitions. Dijkstra's algorithm is preferable if each edge receives a meaningful cost. The graph can be expanded to a time or capacity-aware representation if the final rules require drones to wait or avoid collisions.

The project separates parsing, graph data, models, and command-line control. This separation makes it possible to test parsing independently and replace the routing algorithm without rewriting input handling.

## Visual Representation

The command-line interface presents simulation information through clearly labeled text output, including:

- The number of drones.
- The number of zones.
- The number of connections.
- The name of the start hub.

Clear labels and predictable formatting improve readability because they allow users to verify parsed input quickly and diagnose invalid maps or incorrect routing behavior. In later development, a text-based visual route display or terminal graph rendering can show paths, zone occupancy, and remaining capacities.

## Project Structure

```text
.
├── graph/       Graph and route representations
├── models/      Domain models for zones and connections
├── parser/      Map parsing and validation
├── main.py      Command-line entry point
└── Makefile     Installation, execution, debugging, and lint commands
```

## Resources

### Classic References

- [Python 3 Documentation](https://docs.python.org/3/) — Python language, standard library, type annotations, and file handling.
- [Python Graph and Pathfinding Concepts](https://en.wikipedia.org/wiki/Graph_theory) — Graph theory terminology and principles.
- [Breadth-First Search](https://en.wikipedia.org/wiki/Breadth-first_search) — Algorithm for finding routes with the fewest transitions.
- [Dijkstra's Algorithm](https://en.wikipedia.org/wiki/Dijkstra%27s_algorithm) — Shortest-path algorithm for weighted graphs.
- [Git Documentation](https://git-scm.com/doc) — Repository and version-control usage.
- [Make Manual](https://www.gnu.org/software/make/manual/) — Makefile commands and target behavior.
- [flake8 Documentation](https://flake8.pycqa.org/) — Python style and linting rules.
- [mypy Documentation](https://mypy.readthedocs.io/) — Static type checking for Python.

### Use of AI

AI was used as a development and documentation assistant. Its tasks included:

- Drafting the project README and organizing it into standard documentation sections.
- Reviewing the repository structure to describe the Makefile, entry point, parser, graph, and model directories accurately.
- Suggesting professional commit and documentation language.

AI was not used to replace project implementation decisions or to generate a final solution. All repository changes should be reviewed, tested, and validated by the project author.

## Roadmap

- Complete graph construction and data-model validation.
- Implement shortest-path routing.
- Add capacity-aware drone assignment.
- Add clear route and simulation output.
- Add automated unit and integration tests.
- Add additional example maps.

## Contributing

Contributions should be focused and maintainable. Run `make lint` before submitting changes, document new map syntax in this README, and add tests for parser or routing behavior when applicable.

## License

No license has been specified for this project. All rights remain with the repository owner until a license is added.
