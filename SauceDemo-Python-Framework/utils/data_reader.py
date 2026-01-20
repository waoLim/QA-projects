"""
Utility module for reading test data from JSON files.
This module provides helper functions to load test data for data-driven testing.
"""

import json
import os


class DataReader:
    """
    Helper class to read test data from JSON files.
    """

    @staticmethod
    def load_json(file_path):
        """
        Load data from a JSON file.
        
        Args:
            file_path: Path to the JSON file
            
        Returns:
            dict or list: Parsed JSON data
            
        Raises:
            FileNotFoundError: If the file doesn't exist
            json.JSONDecodeError: If the file contains invalid JSON
        """
        # Get the absolute path to handle running tests from different directories
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        full_path = os.path.join(base_dir, file_path)
        
        try:
            with open(full_path, 'r', encoding='utf-8') as file:
                return json.load(file)
        except FileNotFoundError:
            raise FileNotFoundError(f"Test data file not found: {full_path}")
        except json.JSONDecodeError as e:
            raise json.JSONDecodeError(f"Invalid JSON in file {full_path}: {str(e)}", e.doc, e.pos)

    @staticmethod
    def get_test_users(file_path="test_data/users.json"):
        """
        Get user credentials from the users JSON file.
        
        Args:
            file_path: Path to users JSON file (default: "test_data/users.json")
            
        Returns:
            dict: User credentials data
        """
        return DataReader.load_json(file_path)

    @staticmethod
    def get_test_products(file_path="test_data/products.json"):
        """
        Get product test data from the products JSON file.
        
        Args:
            file_path: Path to products JSON file (default: "test_data/products.json")
            
        Returns:
            dict: Product test data
        """
        return DataReader.load_json(file_path)

    @staticmethod
    def get_valid_user():
        """
        Get a valid user credential for quick access.
        
        Returns:
            dict: Valid user credentials
        """
        users = DataReader.get_test_users()
        return users.get("valid_user", {})

    @staticmethod
    def get_invalid_users():
        """
        Get list of invalid user credentials.
        
        Returns:
            list: List of invalid user credential dictionaries
        """
        users = DataReader.get_test_users()
        return users.get("invalid_users", [])