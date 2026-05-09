import hashlib
import sys
from pathlib import Path


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    if len(sys.argv) < 2:
        print("Usage: python verify_sha256.py <file_path> [expected_sha256_hash]")
        sys.exit(1)

    file_path = Path(sys.argv[1])

    if not file_path.exists():
        print("File not found.")
        sys.exit(1)

    actual = sha256_file(file_path)
    print("Calculated SHA-256:")
    print(actual)

    if len(sys.argv) >= 3:
        expected = sys.argv[2].strip().lower()
        if actual == expected:
            print("Result: MATCH")
            sys.exit(0)
        else:
            print("Result: NOT MATCH")
            sys.exit(2)


if __name__ == "__main__":
    main()
