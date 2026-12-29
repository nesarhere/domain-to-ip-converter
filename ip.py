

import socket
import sys
from urllib.parse import urlsplit


def clean_domain(text):
    """'https://www.google.com/search' -> 'www.google.com'"""
    text = text.strip()
    if not text:
        return ""
    if "://" not in text:
        text = "//" + text
    try:
        return urlsplit(text).hostname or ""
    except ValueError:
        return ""


def get_ips(domain):
    """Domain er sob IPv4 ar IPv6 address return kore."""
    ipv4, ipv6 = [], []
    for family, _, _, _, address in socket.getaddrinfo(domain, None):
        ip = address[0]
        if family == socket.AF_INET and ip not in ipv4:
            ipv4.append(ip)
        elif family == socket.AF_INET6 and ip not in ipv6:
            ipv6.append(ip)
    return ipv4, ipv6


def show_result(user_input):
    domain = clean_domain(user_input)
    if not domain:
        print("Error: Sothik domain din (jemon: google.com)")
        return False

    try:
        ipv4, ipv6 = get_ips(domain)
    except (socket.gaierror, UnicodeError):
        print(f"Error: '{domain}' er IP pawa jayni. Domain ar internet check korun.")
        return False

    print(f"\nDomain : {domain}")
    for ip in ipv4:
        print(f"IPv4   : {ip}")
    for ip in ipv6:
        print(f"IPv6   : {ip}")
    return True


def main():
    # Command line theke: python domain_to_ip.py google.com github.com
    if len(sys.argv) > 1:
        results = [show_result(arg) for arg in sys.argv[1:]]
        sys.exit(0 if all(results) else 1)

    print("=== Domain to IP Converter ===")
    print("Ber hote 'exit' likhun.")
    while True:
        try:
            user_input = input("\nDomain din: ").strip()
        except (KeyboardInterrupt, EOFError):
            print()
            break
        if user_input.lower() in ("exit", "quit", "q"):
            break
        show_result(user_input)


if __name__ == "__main__":
    main()