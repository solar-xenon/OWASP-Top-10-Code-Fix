# Secure: Validates URL + enforces allowlist + blocks private IP ranges

import requests
from urllib.parse import urlparse
import ipaddress

ALLOWED_HOSTS = {"example.com", "api.example.com"}

def is_private_ip(host):
    try:
        ip = ipaddress.ip_address(host)
        return ip.is_private
    except ValueError:
        return False

def safe_fetch(user_input_url: str):
    parsed = urlparse(user_input_url)

    # Only allow http/https
    if parsed.scheme not in ("http", "https"):
        raise ValueError("Invalid URL scheme")

    host = parsed.hostname

    # Block private/internal IPs
    if is_private_ip(host):
        raise ValueError("Private IPs are not allowed")

    # Enforce allowlist
    if host not in ALLOWED_HOSTS:
        raise ValueError("Host not allowed")

    response = requests.get(user_input_url, timeout=5)
    return response.text

url = input("Enter URL: ")

try:
    print(safe_fetch(url))
except Exception as e:
    print(f"Error: {e}")
