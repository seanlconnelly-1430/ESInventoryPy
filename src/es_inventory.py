"""
Elasticsearch Inventory Tool
Connects to Elasticsearch, retrieves indexes, and saves results for processing.
"""

from elasticsearch import Elasticsearch
from typing import List, Dict, Any
import json
from datetime import datetime
import os
from dotenv import load_dotenv

class ESInventory:
    """Handles Elasticsearch connection and index inventory operations."""
    
    def __init__(self, host: str = "localhost", port: int = 9200, 
                 scheme: str = "http", username: str = None, password: str = None,
                 api_key: str = None):
        """
        Initialize Elasticsearch connection.
        
        Args:
            host: Elasticsearch host (default: localhost)
            port: Elasticsearch port (default: 9200)
            scheme: Connection scheme, http or https (default: http)
            username: Optional username for authentication
            password: Optional password for authentication
            api_key: Optional API key for authentication (alternative to username/password)
        """
        connection_params = {
            "hosts": [f"{scheme}://{host}:{port}"]
        }
        
        if api_key:
            connection_params["api_key"] = api_key
        elif username and password:
            connection_params["basic_auth"] = (username, password)
        
        self.es = Elasticsearch(**connection_params)
        self.indexes_data = []
    
    def test_connection(self) -> bool:
        """
        Test the Elasticsearch connection.
        
        Returns:
            bool: True if connection is successful, False otherwise
        """
        try:
            info = self.es.info()
            print(f"Connected to Elasticsearch cluster: {info['cluster_name']}")
            print(f"Version: {info['version']['number']}")
            return True
        except (ConnectionError, TimeoutError) as e:
            print(f"Connection failed: {str(e)}")
            return False
    
    def get_indexes(self) -> List[Dict[str, Any]]:
        """
        Retrieve all indexes from Elasticsearch.
        
        Returns:
            List of dictionaries containing index information
        """
        try:
            # Get index stats for detailed information
            indexes = self.es.cat.indices(format="json", bytes="b")
            
            # Convert to plain list if it's an API response object
            self.indexes_data = list(indexes)
            print(f"Retrieved {len(self.indexes_data)} indexes")
            return self.indexes_data
        
        except (ConnectionError, TimeoutError) as e:
            print(f"Error retrieving indexes: {str(e)}")
            return []
    
    def save_to_json(self, filename: str = None) -> str:
        """
        Save index data to JSON file.
        
        Args:
            filename: Output filename (default: es_indexes_TIMESTAMP.json)
        
        Returns:
            str: Path to saved file
        """
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"es_indexes_{timestamp}.json"
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(self.indexes_data, f, indent=2)
        
        print(f"Index data saved to: {filename}")
        return filename
    
    def get_index_summary(self) -> Dict[str, Any]:
        """
        Generate a summary of the index inventory.
        
        Returns:
            Dictionary containing summary statistics
        """
        if not self.indexes_data:
            return {}
        
        total_docs = sum(int(idx.get('docs.count', 0)) for idx in self.indexes_data)
        total_size_bytes = sum(int(idx.get('store.size', 0)) for idx in self.indexes_data)
        total_size_mb = total_size_bytes / (1024 * 1024)
        
        summary = {
            "total_indexes": len(self.indexes_data),
            "total_documents": total_docs,
            "total_size_mb": round(total_size_mb, 2),
            "index_names": [idx['index'] for idx in self.indexes_data]
        }
        
        return summary


def main():
    """Main execution function."""
    # Load environment variables from .env file
    load_dotenv()
    
    # Configuration - Load from environment variables
    ES_HOST = os.getenv('ES_HOST', 'localhost')
    ES_PORT = int(os.getenv('ES_PORT', '9200'))
    ES_SCHEME = os.getenv('ES_SCHEME', 'http')
    ES_API_KEY = os.getenv('ES_API_KEY')
    ES_USERNAME = os.getenv('ES_USERNAME')
    ES_PASSWORD = os.getenv('ES_PASSWORD')
    
    # Initialize the inventory tool
    inventory = ESInventory(
        host=ES_HOST,
        port=ES_PORT,
        scheme=ES_SCHEME,
        api_key=ES_API_KEY,
        username=ES_USERNAME,
        password=ES_PASSWORD
    )
    
    # Test connection
    if not inventory.test_connection():
        print("Failed to connect to Elasticsearch. Please check your configuration.")
        return
    
    # Retrieve indexes
    indexes = inventory.get_indexes()
    
    if indexes:
        # Save to JSON file
        output_file = inventory.save_to_json()
        
        # Display summary
        summary = inventory.get_index_summary()
        print("\n=== Elasticsearch Index Summary ===")
        print(f"Total Indexes: {summary['total_indexes']}")
        print(f"Total Documents: {summary['total_documents']}")
        print(f"Total Size: {summary['total_size_mb']} MB")
        print("\nIndex Names:")
        for name in summary['index_names']:
            print(f"  - {name}")
        
        print(f"\nFull data available in: {output_file}")


if __name__ == "__main__":
    main()
