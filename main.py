import argparse

from modules.domain_info import lookup
from modules.ip_info import lookup as ip_lookup
from modules.dns_recon import records
from modules.social_media import check


parser = argparse.ArgumentParser()

parser.add_argument("--domain")

parser.add_argument("--ip")

parser.add_argument("--user")

args = parser.parse_args()


if args.domain:

    print(

        lookup(

            args.domain

        )

    )

    print(

        records(

            args.domain

        )

    )


if args.ip:

    print(

        ip_lookup(

            args.ip

        )

    )


if args.user:

    print(

        check(

            args.user

        )

    )