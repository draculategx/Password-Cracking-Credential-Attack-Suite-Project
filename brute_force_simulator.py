import itertools
CHARSETS = {
    "Lowercase letters": "abcdefghijklmnopqrstuvwxyz",
    "Uppercase letters": "ABCDEFGHIJKLMNOPQRSTUVWXYZ",
    "Numbers": "0123456789",
    "Lowercase + numbers": "abcdefghijklmnopqrstuvwxyz0123456789",
    "Letters + numbers": "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789",
    "Letters + numbers + symbols": (
        "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
        "!@#$%^&*()-_=+[]{}"
    ),
}


def estimate_search_space(max_length, charset_size):
    if max_length < 1 or charset_size < 1:
        return 0
    if charset_size == 1:
        return max_length
    return int((charset_size ** (max_length + 1) - charset_size) / (charset_size - 1))


def format_duration(seconds):
    if seconds < 1:
        return "less than 1 second"
    if seconds < 60:
        return f"{seconds:.1f} seconds"
    if seconds < 3600:
        return f"{seconds / 60:.1f} minutes"
    if seconds < 86400:
        return f"{seconds / 3600:.1f} hours"
    if seconds < 31536000:
        return f"{seconds / 86400:.1f} days"

    years = seconds / 31536000
    if years < 1000:
        return f"{years:.1f} years"
    if years < 1_000_000:
        return f"{years / 1000:.1f} thousand years"
    return f"{years:.2e} years"


def simulate_character_search(target, charset, guesses_per_second=1000, candidate_limit=100000):
    if not target:
        raise ValueError("Target password cannot be empty")
    if not charset:
        raise ValueError("Character set cannot be empty")

    unique_charset = "".join(dict.fromkeys(charset))
    max_length = len(target)
    attempts = 0
    found = False

    for length in range(1, max_length + 1):
        for candidate_tuple in itertools.product(unique_charset, repeat=length):
            candidate = "".join(candidate_tuple)
            attempts += 1

            if candidate == target:
                found = True
                break

            if attempts >= candidate_limit:
                break

        if found or attempts >= candidate_limit:
            break

    search_space = estimate_search_space(max_length, len(unique_charset))
    elapsed_seconds = attempts / max(guesses_per_second, 1)

    return {
        "found": found,
        "attempts": attempts,
        "elapsed_seconds": elapsed_seconds,
        "candidate_limit_reached": attempts >= candidate_limit,
        "search_space": search_space,
        "average_time": format_duration(
            (search_space / 2) / max(guesses_per_second, 1)
        ),
        "worst_time": format_duration(
            search_space / max(guesses_per_second, 1)
        ),
    }


def simulate_wordlist(target, candidates):
    if not target:
        raise ValueError("Target password cannot be empty")

    attempts = 0
    for attempt, candidate in enumerate(candidates, start=1):
        attempts = attempt
        if candidate == target:
            return {
                "found": True,
                "attempts": attempts,
                "matched_candidate": candidate,
            }

    return {
        "found": False,
        "attempts": attempts,
        "matched_candidate": None,
    }
