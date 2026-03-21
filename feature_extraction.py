from urllib.parse import urlparse

def extract_features(url):

    length = len(url)
    dots = url.count(".")
    hyphen = url.count("-")
    slash = url.count("/")
    https = 1 if "https" in url else 0
    at_symbol = 1 if "@" in url else 0

    return [length, dots, hyphen, slash, https, at_symbol]