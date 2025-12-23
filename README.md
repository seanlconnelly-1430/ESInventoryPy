# Elasticsearch Inventory Tool

A Python tool for connecting to Elasticsearch, retrieving index information, and saving results for additional processing.

## Features

- Connect to Elasticsearch endpoints (HTTP/HTTPS)
- Support for authentication (username/password)
- Retrieve comprehensive list of all indexes
- Export index data to JSON format
- Generate summary statistics (total indexes, documents, storage size)
- Structured data for further Python processing

## Installation

1. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   .\venv\Scripts\activate  # Windows
   source venv/bin/activate  # Unix/MacOS
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Configuration

Edit the configuration variables in `src/es_inventory.py`:

```python
ES_HOST = "localhost"       # Your Elasticsearch host
ES_PORT = 9200             # Your Elasticsearch port
ES_SCHEME = "http"         # "http" or "https"
ES_USERNAME = None         # Username if authentication required
ES_PASSWORD = None         # Password if authentication required
```

## Usage

Run the inventory tool:
```bash
python src/es_inventory.py
```

The tool will:
1. Connect to your Elasticsearch endpoint
2. Retrieve all indexes
3. Save results to `es_indexes_TIMESTAMP.json`
4. Display a summary of the inventory

## Output Format

The JSON output contains detailed information for each index:
- Index name
- Document count
- Storage size
- Primary/replica shard counts
- Health status
- And more...

## Using the Data in Python

```python
from src.es_inventory import ESInventory

# Initialize and retrieve data
inventory = ESInventory(host="your-host", port=9200)
inventory.test_connection()
indexes = inventory.get_indexes()

# Access the data
for index in indexes:
    print(f"Index: {index['index']}, Docs: {index['docs.count']}")

# Save for later processing
inventory.save_to_json("my_indexes.json")
```

## Requirements

- Python 3.7+
- Elasticsearch 7.x or 8.x
- Network access to Elasticsearch endpoint
