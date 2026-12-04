
import re
import requests


CIRCL_API = "https://hashlookup.circl.lu/lookup"


def identify_hash(hash_value):

    value = hash_value.strip().lower()

    formats = {
        32: "MD5",
        40: "SHA-1",
        64: "SHA-256"
    }

    if not re.fullmatch(r"[a-f0-9]+", value):
        return {
            "valid": False,
            "error": "Invalid hash format."
        }

    algorithm = formats.get(len(value))

    if not algorithm:
        return {
            "valid": False,
            "error": "Only MD5, SHA-1 and SHA-256 are supported."
        }

    return {
        "valid": True,
        "algorithm": algorithm,
        "hash": value.upper()
    }


def lookup_hash(hash_value):

    info = identify_hash(hash_value)

    if not info["valid"]:
        return info

    algorithm = info["algorithm"].lower()

    url = f"{CIRCL_API}/{algorithm}/{info['hash']}"

    try:

        response = requests.get(
            url,
            headers={"Accept": "application/json"},
            timeout=(3, 8)
        )

        if response.status_code == 404:
            return {
                **info,
                "found": False,
                "message": "Hash not found in CIRCL database."
            }

        response.raise_for_status()

        data = response.json()

        return {
            **info,
            "found": True,
            "source": "CIRCL Hashlookup",
            "filename": data.get("FileName", "Unknown"),
            "filesize": data.get("FileSize", "Unknown"),
            "database": data.get("db", "Unknown"),
            "product": data.get("ProductCode", {}),
            "operating_system": data.get("OpSystemCode", {}),
            "metadata": data
        }

    except requests.exceptions.Timeout:
        return {
            **info,
            "error": "CIRCL API timed out."
        }

    except requests.exceptions.ConnectionError:
        return {
            **info,
            "error": "Cannot connect to CIRCL API."
        }

    except requests.exceptions.RequestException as error:
        return {
            **info,
            "error": str(error)
        }
