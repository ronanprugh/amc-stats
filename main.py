import requests

response = requests.get(
    "https://api.amctheatres.com/v3/amc-accounts/1859233/orders/",
    headers={
        "X-AMC-Vendor-Key": "key"
    }
)

print(response)