
import argparse
import hashlib
import hmac
import json
import os
import sys
import time
from datetime import datetime
from pathlib import Path


def sha256_file(path):
    h = hashlib.sha256()

    with open(path, "rb") as file:
        while chunk := file.read(65536):
            h.update(chunk)

    return h.hexdigest()


def scan(folder):
    root = Path(folder)

    if not root.is_dir():
        raise SystemExit(f"Folder not found: {folder}")

    return {
        p.relative_to(root).as_posix(): sha256_file(p)
        for p in sorted(root.rglob("*"))
        if p.is_file()
    }


def sign(files):
    key = os.environ.get("INTEGRITY_KEY")

    if not key:
        return None

    data = json.dumps(files, sort_keys=True).encode()

    return hmac.new(
        key.encode(),
        data,
        hashlib.sha256
    ).hexdigest()


def create_baseline(folder, manifest):
    files = scan(folder)

    record = {
        "created": datetime.now().isoformat(timespec="seconds"),
        "files": files,
        "signature": sign(files)
    }

    Path(manifest).write_text(
        json.dumps(record, indent=2),
        encoding="utf-8"
    )

    status = "signed" if record["signature"] else "unsigned"

    print(f"Baseline saved: {len(files)} files")
    print(f"Manifest: {manifest}")
    print(f"Protection: {status}")


def verify(folder, manifest):
    record = json.loads(
        Path(manifest).read_text(encoding="utf-8")
    )

    old = record["files"]
    signature = record.get("signature")
    key = os.environ.get("INTEGRITY_KEY")

    if signature:
        if not key:
            print("ALERT: HMAC key not provided")
            return False

        expected = sign(old)

        if not hmac.compare_digest(expected, signature):
            print("ALERT: Baseline signature INVALID")
            return False

    elif key:
        print("ALERT: Baseline is not HMAC protected")
        return False

    new = scan(folder)

    modified = [
        n for n in old
        if n in new and old[n] != new[n]
    ]

    deleted = [
        n for n in old
        if n not in new
    ]

    added = [
        n for n in new
        if n not in old
    ]

    for name in modified:
        print("MODIFIED:", name)

    for name in deleted:
        print("DELETED:", name)

    for name in added:
        print("ADDED:", name)

    if not modified and not deleted and not added:
        print("RESULT: PASS - Integrity intact")
        return True

    print("RESULT: FAIL - Integrity violated")
    return False


def watch(folder, manifest, interval):
    print(f"Monitoring {folder} every {interval} seconds.")
    print("Press Ctrl+C to stop.")

    try:
        while True:
            print(f"\n[{datetime.now():%H:%M:%S}]")
            verify(folder, manifest)
            time.sleep(interval)

    except KeyboardInterrupt:
        print("\nMonitoring stopped.")


def main():
    parser = argparse.ArgumentParser(
        description="SHA-256 Data Integrity Checker"
    )

    parser.add_argument(
        "command",
        choices=["baseline", "verify", "watch"]
    )

    parser.add_argument("folder")

    parser.add_argument(
        "-m", "--manifest",
        default="baseline.json"
    )

    parser.add_argument(
        "-i", "--interval",
        type=int,
        default=5
    )

    args = parser.parse_args()

    if args.command == "baseline":
        create_baseline(args.folder, args.manifest)

    elif args.command == "verify":
        success = verify(args.folder, args.manifest)

        if not success:
            sys.exit(1)

    elif args.command == "watch":
        watch(args.folder, args.manifest, args.interval)


if __name__ == "__main__":
    main()
