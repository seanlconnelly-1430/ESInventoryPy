# Elasticsearch Inventory Tool - Copilot Instructions

## Project Overview
Python tool for connecting to Elasticsearch endpoints, retrieving index inventory, and exporting data for further analysis. Built with the official Elasticsearch Python client.

## Architecture
- **Main module**: [src/es_inventory.py](../src/es_inventory.py) contains the `ESInventory` class
- Single-file design for simplicity - all functionality in one module
- Class-based approach: instantiate `ESInventory` with connection parameters, call methods to retrieve/save data
- Data flow: Connect → Retrieve indexes → Store in memory (`indexes_data`) → Export to JSON

## Key Components
- `ESInventory` class: Manages connection and operations
  - `test_connection()`: Validates connectivity before operations
  - `get_indexes()`: Retrieves all indexes using `cat.indices` API
  - `save_to_json()`: Exports data with timestamp-based naming
  - `get_index_summary()`: Aggregates statistics from retrieved data

## Development Guidelines
- Use type hints for all function parameters and return values
- Write docstrings following Google style (Args, Returns sections)
- Handle Elasticsearch-specific exceptions: `ConnectionError`, `TimeoutError`
- Always specify `encoding='utf-8'` when opening files
- Use `.venv` virtual environment (already configured)

## Configuration Pattern
Update connection parameters at the top of `main()` function:
```python
ES_HOST = "localhost"
ES_PORT = 9200
ES_SCHEME = "http"  # or "https"
ES_USERNAME = None  # Set for auth
ES_PASSWORD = None  # Set for auth
```

## Running the Tool
```bash
# Activate virtual environment (if not active)
.\.venv\Scripts\activate

# Run the inventory tool
.\.venv\Scripts\python.exe src\es_inventory.py
```

## Dependencies
- `elasticsearch>=8.0.0,<9.0.0` - Official Elasticsearch Python client
- Managed via `requirements.txt`
- Install with: `pip install -r requirements.txt`

## Output Format
- JSON files named `es_indexes_YYYYMMDD_HHMMSS.json`
- Contains array of index objects with fields: `index`, `docs.count`, `store.size`, health status, etc.
- Files saved to project root (excluded from git via `.gitignore`)

## Python Environment
- Python 3.13.3 (virtual environment in `.venv/`)
- Always use `.venv\Scripts\python.exe` for terminal commands
- Pylance configured for type checking and linting
