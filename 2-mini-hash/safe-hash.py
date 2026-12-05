#!/usr/bin/env python3

import hashlib
import secrets

CHARSET = "0123456789"
PWD_LGT = 11
NO_PASS = 10


def generate_password(length: int = PWD_LGT, charset: str = CHARSET) -> str:
    return "".join(secrets.choice(charset) for _ in range(length))


def md5_hash(text: str) -> str:
    return hashlib.md5(text.encode("utf-8")).hexdigest()


def main() -> None:
    for _ in range(NO_PASS):
        print(md5_hash(generate_password()))


if __name__ == "__main__":
    main()
