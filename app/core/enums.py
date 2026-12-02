from enum import Enum


class LogSource(str, Enum):
    NGINX = "nginx"
    FIREWALL = "firewall"
    API_GATEWAY = "api_gateway"
