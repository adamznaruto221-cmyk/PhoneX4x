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
            struct.pack("<HHIII", key_offsets[i], fmt, raw_len, padded_len, data_offsets[i])
        )

    header = struct.pack(
        "<IIIII",
        0x46535000,
        0x00000101,
        key_table_offset,
        data_table_offset,
        len(entries),
    )
    return header + bytes(index_table) + bytes(key_table) + bytes(data_table)


def write_minimal_png(path: str) -> None:
    png = (
        b"\x89PNG\r\n\x1a\n"
        b"\x00\x00\x00\rIHDR\x00\x00\x00\x01\x00\x00\x00\x01\x08\x06\x00\x00\x00\x1f\x15\xc4\x89"
        b"\x00\x00\x00\rIDATx\x9cc```b\x00\x00\x00\x05\x00\x01\r\n-\xb4"
        b"\x00\x00\x00\x00IEND\xaeB`\x82"
    )
    with open(path, "wb") as f:
        f.write(png)


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate PS4 param.sfo")
    parser.add_argument("out_dir", nargs="?", default=None)
    parser.add_argument("--env", default="pkg/pkg.env")
    parser.add_argument("--out", default=None)
    parser.add_argument("--title", default=None)
    parser.add_argument("--title-id", default=None)
    parser.add_argument("--content-id", default=None)
    args, _
