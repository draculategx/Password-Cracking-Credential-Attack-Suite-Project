
import hashlib
import requests

def check_password_breach(password):

    if not password:
        raise ValueError("Password cannot be empty")

    # Generate SHA-1 hash locally
    sha1_hash = hashlib.sha1(
        password.encode("utf-8")
    ).hexdigest().upper()

    # Split hash into prefix and suffix
    prefix = sha1_hash[:5]
    suffix = sha1_hash[5:]

    # Query HIBP API
    url = f"https://api.pwnedpasswords.com/range/{prefix}"

    headers = {
        "Add-Padding": "true",
        "User-Agent": "Password-Security-Toolkit"
    }

    response = requests.get(
        url,
        headers=headers,
        timeout=(3, 8)
    )

    response.raise_for_status()

    # Compare suffix locally
    for line in response.text.splitlines():

        parts = line.split(":")

        if len(parts) != 2:
            continue

        returned_suffix, count = parts

        if returned_suffix.upper() == suffix:
            return {
                "pwned": True,
                "count": int(count)
            }

    return {
        "pwned": False,
        "count": 0
    }
