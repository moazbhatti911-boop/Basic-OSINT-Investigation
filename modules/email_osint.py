import importlib

# Import dns.resolver dynamically to avoid static import-resolution issues
try:
    dns = importlib.import_module("dns")
    resolver = importlib.import_module("dns.resolver")
except ImportError:
    dns = None
    resolver = None

def mx_check(email):

    domain = email.split("@")[1]

    try:

        records = dns.resolver.resolve(

            domain,

            'MX'

        )

        return {

            "valid": True,

            "mx": [

                str(r.exchange)

                for r in records

            ]

        }

    except:

        return {

            "valid": False

        }