# FLY_IN

FLY_IN is a Python drone-routing and pathfinding simulation project. It reads a map description from a file, validates it, and builds an in-memory graph that can be used to coordinate drones between zones.

> **Project status:** the map parser and command-line entry point are under active development. Route finding and the full simulation loop are not yet implemented.

## Features

- Command-line interface for loading a map file
- Map parsing with line-numbered validation errors
- Support for zones, drone counts, and connection capacity metadata
- Graph-based representation for future route and simulation logic
- Make targets for installation, execution, debugging, and linting

## Requirements

- Python 3.10 or newer
- GNU Make
- `flake8` and `mypy` for linting (installed with `make install`)

## Getting Started

Clone the repository:

```bash
git clone https://github.com/eenassir/Fly_in.git
cd Fly_in
```

Install the development tools:

```bash
make install
```

Run the application with a map file:

```bash
make run MAP=maps/example.txt
```

You can also run it directly:

```bash
python3 main.py <map_file>
```

## Map File Format

The exact map format is defined by `parser/Parser.py`. Map files should contain:

- A first line specifying the number of drones
- Zone declarations
- Optional connection declarations
- `#`-prefixed comments for human-readable annotations

Example:

```text
# Number of drones
5

# Define zones using the parser's supported zone syntax
start_hub: ...
end_hub: ...
```

> The example above is illustrative; use the syntax currently implemented in `parser/Parser.py` for a complete and valid map.

## Make Targets

| Target | Description |
|---|---|
| `make install` | Install `flake8` and `mypy` |
| `make run MAP=...` | Run FLY_IN with the selected map |
| `make debug MAP=...` | Run the application with Python's debugger |
| `make lint` | Run standard lint and type checks |
| `make lint-strict` | Run strict `mypy` checks |
| `make clean` | Remove Python and lint cache directories |

## Project Structure

```text
.
├── graph/       Graph and route representations
├── models/      Domain models for zones and connections
├── parser/      Map parsing and validation
├── main.py      Command-line entry point
└── Makefile     Development and execution commands
```

## Development

Run the standard checks:

```bash
make lint
```

For stricter static type validation:

```bash
make lint-strict
```

Remove generated cache files:

```bash
make clean
```

## Roadmap

- Complete graph construction
- Implement drone routing and pathfinding
- Add route optimization and collision avoidance
- Produce simulation results and progress reporting
- Add automated tests and example map files

## Contributing

Contributions are welcome. Please keep changes focused, follow the existing Python style, and run the lint checks before submitting a pull request.

## License

No license has been specified for this project. All rights remain with the repository owner until a license is added.
