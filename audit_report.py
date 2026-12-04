import re
from datetime import datetime

from password_analyzer import analyze_password


def generate_audit_report(passwords, policy=None, breach_results=None):
    policy = policy or {
        "min_length": 12,
        "require_uppercase": True,
        "require_lowercase": True,
        "require_number": True,
        "require_symbol": True,
    }
    breach_results = breach_results or {}

    checked_passwords = [password for password in passwords if password]
    findings = []
    compliant_count = 0

    for index, password in enumerate(checked_passwords, start=1):
        result = analyze_password(password)
        policy_failures = []

        if len(password) < policy["min_length"]:
            policy_failures.append(
                f"minimum length of {policy['min_length']}"
            )
        if policy["require_uppercase"] and not re.search(r"[A-Z]", password):
            policy_failures.append("uppercase letter")
        if policy["require_lowercase"] and not re.search(r"[a-z]", password):
            policy_failures.append("lowercase letter")
        if policy["require_number"] and not re.search(r"\d", password):
            policy_failures.append("number")
        if policy["require_symbol"] and not re.search(r"[^A-Za-z0-9]", password):
            policy_failures.append("symbol")

        breach_count = breach_results.get(password, 0)
        breached = breach_count > 0
        policy_compliant = not policy_failures

        if policy_compliant and not breached and result["score"] >= 3:
            compliant_count += 1

        findings.append({
            "label": f"Password #{index}",
            "strength": result["strength"],
            "score": result["score"],
            "policy_compliant": policy_compliant,
            "policy_failures": policy_failures,
            "breach_count": breach_count,
            "crack_time": result["crack_time"],
        })

    total = len(findings)
    at_risk = total - compliant_count
    risk_level = "High" if at_risk > total / 2 else "Medium" if at_risk else "Low"

    lines = [
        "PASSWORD SECURITY AUDIT REPORT",
        "=" * 32,
        f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        "",
        "EXECUTIVE SUMMARY",
        "-" * 17,
        f"Passwords assessed: {total}",
        f"Compliant passwords: {compliant_count}",
        f"Passwords requiring attention: {at_risk}",
        f"Overall risk level: {risk_level}",
        "",
        "POLICY",
        "-" * 6,
        f"Minimum length: {policy['min_length']} characters",
        f"Uppercase required: {'Yes' if policy['require_uppercase'] else 'No'}",
        f"Lowercase required: {'Yes' if policy['require_lowercase'] else 'No'}",
        f"Number required: {'Yes' if policy['require_number'] else 'No'}",
        f"Symbol required: {'Yes' if policy['require_symbol'] else 'No'}",
        "",
        "FINDINGS",
        "-" * 8,
    ]

    if not findings:
        lines.append("No passwords were provided.")
    else:
        for finding in findings:
            lines.extend([
                f"[{finding['label']}]",
                f"  Strength: {finding['strength']} ({finding['score']}/4)",
                f"  Policy: {'Compliant' if finding['policy_compliant'] else 'Non-compliant'}",
                f"  Estimated difficulty: {finding['crack_time']}",
                f"  Breach exposure: {finding['breach_count']:,}",
            ])
            if finding["policy_failures"]:
                lines.append(
                    "  Missing requirements: "
                    + ", ".join(finding["policy_failures"])
                )
            lines.append("")

    lines.extend([
        "RECOMMENDATIONS",
        "-" * 15,
        "1. Use passwords that meet the full policy and score Strong or Very Strong.",
        "2. Replace reused or breached passwords with unique replacements.",
        "3. Prefer a password manager and multifactor authentication.",
        "4. Do not store or transmit the raw passwords used for this assessment.",
    ])

    return {
        "total": total,
        "compliant": compliant_count,
        "at_risk": at_risk,
        "risk_level": risk_level,
        "findings": findings,
        "text": "\n".join(lines),
    }
