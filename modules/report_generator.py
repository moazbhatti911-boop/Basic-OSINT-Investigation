import json


def save_json(

        filename,

        data

):

    with open(

            filename,

            "w",

            encoding="utf8"

    ) as f:

        json.dump(

            data,

            f,

            indent=4

        )