# Domain to IP Converter

A simple Python tool to find the IPv4 and IPv6 addresses of any domain or URL.

## Features

- Accepts a domain (`github.com`) or a full URL (`https://github.com/login`)
- Shows both IPv4 and IPv6 addresses
- Can check several domains at once
- No external libraries needed

## Requirements

Python 3

## Usage

Interactive mode:

```bash
python domain_to_ip.py
```

Type `exit` to quit.

Command line mode:

```bash
python domain_to_ip.py google.com github.com
```

## Example Output

The IP address may differ depending on your location and time.

```
Domain : github.com
IPv4   : 140.82.114.4
```

## Note

Sites behind a CDN such as Cloudflare return the CDN's IP address. Opening that IP directly in a browser may show an error (for example, Cloudflare error 1003).
