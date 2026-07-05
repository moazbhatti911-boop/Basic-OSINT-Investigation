# OSINT Toolkit

A modular Python-based Open Source Intelligence (OSINT) toolkit for gathering publicly available information about domains, IP addresses, email infrastructure, and usernames.

> **Disclaimer:** This project is intended for educational purposes, authorized security assessments, and asset inventory activities only.

---

## Features

### Domain Intelligence

* WHOIS lookup
* Registrar information
* Creation and expiration dates
* Name server discovery

### DNS Reconnaissance

* A records
* AAAA records
* MX records
* TXT records
* NS records
* Basic subdomain brute-forcing

### IP Intelligence

* Geolocation lookup
* ASN information
* ISP identification
* Country and region details

### Email OSINT

* Email syntax validation
* MX record verification
* Mail server discovery

### Username Enumeration

Supported platforms:

* GitHub
* X (Twitter)
* Instagram
* Reddit
* TikTok
* Pinterest
* Medium
* GitLab
* Keybase
* Dev.to

### Reporting

* JSON report export
* HTML report generation

---

## Project Structure

```text
osint-toolkit/
├── README.md
├── requirements.txt
├── config.py
├── main.py
├── modules/
│   ├── domain_info.py
│   ├── dns_recon.py
│   ├── ip_info.py
│   ├── email_osint.py
│   ├── social_media.py
│   └── report_generator.py
├── utils/
│   ├── logger.py
│   └── validators.py
└── wordlists/
    └── subdomains.txt
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/osint-toolkit.git

cd osint-toolkit
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it.

Linux/macOS:

```bash
source venv/bin/activate
```

Windows:

```powershell
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Requirements

```txt
requests
python-whois
dnspython
rich
jinja2
email-validator
```

---

## Usage

### Domain Lookup

```bash
python main.py --domain example.com
```

---

### IP Intelligence

```bash
python main.py --ip 8.8.8.8
```

---

### Username Enumeration

```bash
python main.py --user johndoe
```

---

### Email Analysis

```bash
python main.py --email admin@example.com
```

---

## Example Output

### Domain Information

```json
{
  "domain": "example.com",
  "registrar": "Example Registrar",
  "creation_date": "2020-01-01",
  "expiration_date": "2030-01-01",
  "name_servers": [
      "ns1.example.com",
      "ns2.example.com"
  ]
}
```

### DNS Records

```json
{
  "A": [
      "93.184.216.34"
  ],
  "MX": [
      "mail.example.com"
  ],
  "NS": [
      "ns1.example.com"
  ]
}
```

### IP Intelligence

```json
{
  "country": "United States",
  "regionName": "California",
  "isp": "Google LLC",
  "as": "AS15169 Google LLC"
}
```

---

## Reports

Generate JSON reports:

```python
save_json(
    "report.json",
    data
)
```

Generate HTML reports:

```python
save_html(
    "report.html",
    data
)
```

---

## Wordlists

Subdomain enumeration uses:

```text
wordlists/subdomains.txt
```

Example:

```text
www
mail
api
dev
admin
portal
vpn
cdn
blog
shop
```

---

## Roadmap

* Multithreading support
* Async requests
* CSV export
* Docker support
* Rich terminal tables
* Improved HTML templates
* Passive subdomain APIs
* Unit testing with pytest
* Caching mechanisms

---

## Disclaimer

This software is intended solely for educational purposes, research, asset inventory, and authorized security assessments.

Users are responsible for ensuring that they have proper authorization before collecting information about domains, systems, or accounts.

The developers assume no liability for misuse of this project.

---

## License

MIT License

Copyright (c) 2026

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files to deal in the Software without restriction.
