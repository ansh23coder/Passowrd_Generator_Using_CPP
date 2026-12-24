import secrets
import string


def generate_password(
    length: int = 16,
    uppercase: bool = True,
    lowercase: bool = True,
    digits: bool = True,
    symbols: bool = True,
    exclude_ambiguous: bool = False,
    custom_symbols: str | None = None,
    exclude_chars: str = ""
) -> str:

    if not 8 <= length <= 128:
        raise ValueError("Password length must be between 8 and 128")

    excluded = set(exclude_chars)

    if exclude_ambiguous:
        excluded.update("0Ol1I")

    categories = [
        (uppercase, string.ascii_uppercase),
        (lowercase, string.ascii_lowercase),
        (digits, string.digits),
        (symbols, string.punctuation if custom_symbols is None else custom_symbols),
    ]

    groups = []

    for enabled, characters in categories:
        if enabled:
            available = "".join(
                dict.fromkeys(c for c in characters if c not in excluded)
            )

            if not available:
                raise ValueError("A selected category has no available characters")

            groups.append(available)

    if not groups:
        raise ValueError("Select at least one character type")

    pool = "".join(groups)

    password = [secrets.choice(group) for group in groups]

    password.extend(
        secrets.choice(pool)
        for _ in range(length - len(groups))
    )

    secrets.SystemRandom().shuffle(password)

    return "".join(password)

