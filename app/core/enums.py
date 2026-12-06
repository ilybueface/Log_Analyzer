from enum import Enum


class LogSource(str, Enum):
    NGINX = "nginx"
    FIREWALL = "firewall"
    API_GATEWAY = "api_gateway"


class LogLevel(str, Enum):
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARN = "WARN"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"
