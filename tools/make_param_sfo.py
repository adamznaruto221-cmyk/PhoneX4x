#!/usr/bin/env python3
import argparse
import os
import struct
import sys


def parse_env(path: str) -> dict:
    data = {}
    if not os.path.exists(path):
        return data
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            data[k.strip()] = v.strip().strip('"').strip("'")
    return data


def build_sfo(entries: list) -> bytes:
    # entries: list of (key, value_bytes, fmt_code)
    # fmt_code: 0x0204 = UTF-8 string (NUL-terminated)
    header_len = 20
    key_table = bytearray()
    data_table = bytearray()
    index_table = bytearray()

    key_offsets = []
    for k, _, _ in entries:
        key_offsets.append(len(key_table))
        key_table.extend(k.encode("ascii") + b"\x00")
    while len(key_table) % 4 != 0:
        key_table.append(0)

    data_offsets = []
    for _, val, _ in entries:
        data_offsets.append(len(data_table))
        data_table.extend(val)
        while len(data_table) % 4 != 0:
            data_table.append(0)

    key_table_offset = header_len + len(entries) * 16
    data_table_offset = key_table_offset + len(key_table)

    for i, (_, val, fmt) in enumerate(entries):
        raw_len = len(val)
        padded_len = raw_len
        while padded_len % 4 != 0:
            padded_len += 1
        index_table.extend(
            struct.pack(
                "<HHIII",
                key_offsets[i],
                fmt,
                raw_len,
                padded_len,
                data_offsets[i],
            )
        )

    header = struct.pack(
        "<IIIII",
        0x46535000,  # \x00PSF
        0x00000101,  # 1.1
        key_table_offset,
        data_table_offset,
        len(entries),
    )
    return header + bytes(index_table) + bytes(key_table) + bytes(data_table)


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate PS4 param.sfo")
    parser.add_argument("--env", default="pkg/pkg.env")
    parser.add_argument("--out", default="sce_sys/param.sfo")
    parser.add_argument("--title", default=None)
    parser.add_argument("--title-id", default=None)
    parser.add_argument("--content-id", default=None)
    args = parser.parse_args()

    env = parse_env(args.env)
    title = args.title or env.get("TITLE") or env.get("APP_TITLE") or "PhoneX4"
    title_id = args.title_id or env.get("TITLE_ID") or "PHNX00001"
    content_id = args.content_id or env.get("CONTENT_ID") or f"UP9000-{title_id}_00-PHONEX4000000000"

    entries = [
        ("APP_TYPE", b"ugh\x00", 0x0204),
        ("APP_VER", b"01.00\x00", 0x0204),
        ("ATTRIBUTE", b"\x00\x00\x00\x00", 0x0404),
        ("CATEGORY", b"gd\x00", 0x0204),
        ("CONTENT_ID", content_id.encode("utf-8") + b"\x00", 0x0204),
        ("TITLE", title.encode("utf-8") + b"\x00", 0x0204),
        ("TITLE_ID", title_id.encode("utf-8") + b"\x00", 0x0204),
    ]
    entries.sort(key=lambda x: x[0])

    out_dir = os.path.dirname(args.out)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)

    sfo_bytes = build_sfo(entries)
    with open(args.out, "wb") as f:
        f.write(sfo_bytes)

    print(f"Wrote {args.out} ({len(sfo_bytes)} bytes) for {title_id}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
