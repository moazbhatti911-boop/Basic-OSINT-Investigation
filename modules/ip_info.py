import requests
from config import IP_API


def lookup(ip):

    try:

        response = requests.get(IP_API.format(ip), timeout=10)

        return response.json()

    except Exception as e:

        return {

            "error": str(e)

        }