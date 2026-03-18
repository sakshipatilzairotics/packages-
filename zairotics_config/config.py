import os
import json

class Config:

    def __init__(self, config_file=None):
        self.config_data = {}

        # Load configuration file if provided
        if config_file:
            self.load_config_file(config_file)

    # Read environment variable
    def get_env(self, key, default=None):
        return os.getenv(key, default)

    # Load JSON configuration file
    def load_config_file(self, file_path):
        try:
            with open(file_path, "r") as file:
                self.config_data = json.load(file)
        except FileNotFoundError:
            print("Configuration file not found.")

    # Get setting from config file
    def get(self, key, default=None):
        return self.config_data.get(key, default)
        