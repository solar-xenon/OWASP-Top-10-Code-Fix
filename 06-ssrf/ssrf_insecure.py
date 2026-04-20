# Insecure: Directly fetches any URL the user provides (classic SSRF)

import requests

url = input("Enter URL: ")
response = requests.get(url)
print(response.text)
