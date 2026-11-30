"""A mountain-lake sunset, sun half-dipped behind dark peaks, a wooden pier leading the eye to the sun, the sun and pink-gold clouds mirrored in still water, pine trees framing the scene."""

import hashlib
import os
import shutil
import sys


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            chunk = f.read(65536)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    src_path = os.path.join(script_dir, "entry.png")

    if not os.path.exists(src_path):
        raise FileNotFoundError(f"Missing entry file: {src_path}")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_dir_abs = os.path.abspath(out_dir)

    if os.path.commonpath([out_dir_abs]) == os.path.commonpath([os.path.abspath(script_dir)]):
        raise RuntimeError("Output directory cannot be the same as the script directory.")

    os.makedirs(out_dir_abs, exist_ok=True)
    dst_path = os.path.join(out_dir_abs, "entry.png")

    shutil.copy2(src_path, dst_path)

    src_hash = sha256_of(src_path)
    dst_hash = sha256_of(dst_path)

    if src_hash != dst_hash:
        raise RuntimeError("Byte-for-byte verification failed: SHA256 mismatch.")

    file_size = os.path.getsize(dst_path)
    print(f"{file_size} bytes -> {dst_path} ({file_size} bytes, sha256 {dst_hash})")

    return 0


if __name__ == "__main__":
    sys.exit(main())
