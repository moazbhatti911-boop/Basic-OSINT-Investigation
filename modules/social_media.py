import requests

from config import SOCIAL_PLATFORMS


def check(username):

    results = {}

    for name, url in SOCIAL_PLATFORMS.items():

        target = url.format(username)

        try:

            r = requests.get(

                target,

                timeout=5

            )

            results[name] = (

                r.status_code == 200

            )

        except:

            results[name] = False

    return results