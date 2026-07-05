import re


def valid_domain(domain):

    pattern = r'^([a-zA-Z0-9-]+\.)+[a-zA-Z]{2,}$'

    return bool(re.match(pattern, domain))


def valid_ip(ip):

    pattern = r'^(\d{1,3}\.){3}\d{1,3}$'

    return bool(re.match(pattern, ip))


def valid_email(email):

    pattern = r'^[^@]+@[^@]+\.[^@]+$'

    return bool(re.match(pattern, email))