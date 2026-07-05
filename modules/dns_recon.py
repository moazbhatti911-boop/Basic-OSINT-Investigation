import importlib

# Import dns.resolver dynamically to avoid static import-resolution issues
try:
    dns = importlib.import_module("dns")
    resolver = importlib.import_module("dns.resolver")
except ImportError:
    dns = None
    resolver = None


def records(domain):

    result = {}

    types = [

        "A",
        "AAAA",
        "MX",
        "TXT",
        "NS"

    ]

    for record_type in types:

        try:

            if resolver is None:
                raise ImportError("dns.resolver not available")

            answers = resolver.resolve(
                domain,
                record_type
            )

            result[record_type] = [

                str(a)

                for a in answers

            ]

        except:

            result[record_type] = []

    return result