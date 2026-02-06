"""
Configuration Reader Utility
"""

import configparser
import os


class ConfigReader:
    """Read and manage application configuration"""
    
    _config = None
    
    @staticmethod
    def load_config():
        """Load configuration from config.ini"""
        if ConfigReader._config is None:
            ConfigReader._config = configparser.ConfigParser()
            config_path = os.path.join(os.path.dirname(__file__), '..', 'config.ini')
            ConfigReader._config.read(config_path)
        return ConfigReader._config
    
    @staticmethod
    def get(section, key, fallback=None):
        """Get configuration value"""
        config = ConfigReader.load_config()
        try:
            return config.get(section if section else 'DEFAULT', key)
        except (configparser.NoSectionError, configparser.NoOptionError):
            return fallback
    
    @staticmethod
    def get_string(section, key, default=None):
        """Get string property"""
        config = ConfigReader.load_config()
        try:
            return config.get(section, key)
        except (configparser.NoSectionError, configparser.NoOptionError):
            return default
    
    @staticmethod
    def get_int(section, key, default=None):
        """Get integer property"""
        try:
            value = ConfigReader.get_string(section, key)
            return int(value)
        except (TypeError, ValueError):
            return default
    
    @staticmethod
    def get_bool(section, key, default=False):
        """Get boolean property"""
        value = ConfigReader.get_string(section, key, str(default))
        return value.lower() in ('true', '1', 'yes', 'on')


# Default values dictionary for direct access
CONFIG = {
    'app_url': ConfigReader.get_string('app', 'url', 'https://app.hyrenet.in/'),
    'app_email': ConfigReader.get_string('app', 'email', 'hyrenet+bugathon@guvi.in'),
    'app_password': ConfigReader.get_string('app', 'password', 'hyrenettest@123'),
    'browser': ConfigReader.get_string('browser', 'name', 'chrome'),
    'headless': ConfigReader.get_bool('browser', 'headless', False),
    'maximize': ConfigReader.get_bool('browser', 'maximize', True),
    'implicit_wait': ConfigReader.get_int('timeouts', 'implicit_wait', 10),
    'explicit_wait': ConfigReader.get_int('timeouts', 'explicit_wait', 20),
    'page_load_timeout': ConfigReader.get_int('timeouts', 'page_load_timeout', 30),
    'screenshot_on_failure': ConfigReader.get_bool('screenshots', 'on_failure', True),
    'screenshot_on_pass': ConfigReader.get_bool('screenshots', 'on_pass', False),
    'report_path': ConfigReader.get_string('paths', 'report_path', 'reports/'),
    'screenshot_path': ConfigReader.get_string('paths', 'screenshot_path', 'screenshots/'),
}
