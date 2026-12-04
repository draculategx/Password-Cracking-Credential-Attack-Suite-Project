
from zxcvbn import zxcvbn


def analyze_password(password):

    if not password:
        return None

    result = zxcvbn(password)

    score = result["score"]

    if score <= 1:
        strength = "Weak"
    elif score == 2:
        strength = "Fair"
    elif score == 3:
        strength = "Strong"
    else:
        strength = "Very Strong"

    return {
        "score": score,
        "strength": strength,
        "guesses": result["guesses"],
        "crack_time": result["crack_times_display"][
            "offline_slow_hashing_1e4_per_second"
        ],
        "suggestions": result["feedback"]["suggestions"],
        "warning": result["feedback"]["warning"]
    }
