#!/usr/bin/env python3
# SPDX-License-Identifier: MIT OR Apache-2.0
# Save format of Hunter x Hunter: Michibikareshi Mono, from the JidouGhost-TL ghidra-wonderswan research wiki.
"""Parser for Hunter x Hunter: Michibikareshi Mono (WonderSwan) cart EEPROM saves.

Layout: 2048-byte cart EEPROM, 4 slots x 0x13E bytes (AUTO SAVE, FILE I-III),
each a copy of RAM 0x0512-0x064F. Validity = marker byte (slot+1) + magic 0x55AA.
No checksum. See save.h in this directory.

Usage:
  python3 parse_save.py <file> [more ...]   print JSON per file
  python3 parse_save.py --fix <in> <out>     repair markers+magic, write copy
"""
import json
import struct
import sys

SIZE = 2048
SLOT_LEN = 0x13E
BASES = (0x000, 0x13E, 0x27C, 0x3BA)
NAMES = ("AUTO SAVE", "FILE I", "FILE II", "FILE III")
MAGIC = 0x55AA

# Procedural names for the 12 location ids the load list can draw (4000:8772
# switches on values 0-11); only 8 and 9 were observed in saves.
LOCATIONS = {
    0: "location 0", 1: "location 1", 2: "location 2", 3: "location 3",
    4: "location 4", 5: "location 5", 6: "location 6", 7: "location 7",
    8: "郊外 (outskirts)", 9: "下町 (downtown)",
    10: "location 10", 11: "location 11",
}


def parse_slot(raw: bytes, idx: int) -> dict:
    assert len(raw) == SLOT_LEN
    marker = raw[0x00]
    magic, = struct.unpack_from("<H", raw, 0x13C)
    valid = marker == idx + 1 and magic == MAGIC
    loc = raw[0x0D]
    hp = list(struct.unpack_from("<18H", raw, 0x24))
    money = list(struct.unpack_from("<18I", raw, 0x48))
    layers = list(struct.unpack_from("<5H", raw, 0x12E))
    return {
        "slot": idx,
        "name": NAMES[idx],
        "offset": BASES[idx],
        "valid": valid,
        "marker": marker,
        "marker_ok": marker == idx + 1,
        "magic": "0x%04x" % magic,
        "magic_ok": magic == MAGIC,
        "game_state_at_save": raw[0x01],
        "resume_state": raw[0x02],
        "month": raw[0x03],
        "day": raw[0x04],
        "hour": raw[0x05],
        "event_start_hour": raw[0x06],
        "minute": raw[0x07],
        "event_start_minute": raw[0x08],
        "time_points": raw[0x09],
        "hunter_points": raw[0x0A],
        "spider_points": raw[0x0B],
        "jenny_points": raw[0x0C],
        "location": loc,
        "location_name": LOCATIONS.get(loc, "location %d (unseen)" % loc),
        "menu_index": raw[0x0E],
        "character": raw[0x0F],
        "story_event": raw[0x10],
        "event_time_cost": raw[0x11],
        "levels": list(raw[0x12:0x24]),
        "hp": hp,
        "money": money,
        "items": list(raw[0x90:0xF4]),
        "flags_b": list(raw[0xF4:0x101]),
        "flags_a": list(raw[0x101:0x121]),
        "unknown_0x121": raw[0x121],
        "event_script_segment": "0x%04x" % struct.unpack_from("<H", raw, 0x122)[0],
        "event_script_position": "0x%04x" % struct.unpack_from("<H", raw, 0x124)[0],
        "event_argument": "0x%04x" % struct.unpack_from("<H", raw, 0x126)[0],
        "text_record": "0x%04x" % struct.unpack_from("<H", raw, 0x128)[0],
        "condition_result": raw[0x12A],
        "condition_value": raw[0x12B],
        "unknown_0x12c": "0x%04x" % struct.unpack_from("<H", raw, 0x12C)[0],
        "scene_layers": ["0x%04x" % v for v in layers],
        "state_064a": raw[0x138],
        "option_setting": raw[0x139],
        "linked_game_bits": "0x%02x" % raw[0x13A],
        "status_flags": "0x%02x" % raw[0x13B],
    }


def parse_image(data: bytes, label: str) -> dict:
    if len(data) < SIZE:
        raise ValueError("%s: expected >= %d bytes, got %d" % (label, SIZE, len(data)))
    data = bytes(data[:SIZE])
    slots = [parse_slot(data[b:b + SLOT_LEN], i) for i, b in enumerate(BASES)]
    tail_nonzero = sum(1 for byte in data[0x4F8:] if byte != 0)
    return {
        "file": label,
        "size": len(data),
        "checksum_ok": True,  # no checksum on this title; validity is marker+magic
        "checksum_note": "no checksum; valid = marker==slot+1 and magic==0x55AA",
        "tail_nonzero_bytes": tail_nonzero,
        "slots": slots,
    }


def fix_image(data: bytes) -> bytes:
    """Return a copy with marker+magic repaired: slots holding any nonzero
    byte get marker=slot+1 and magic 0x55AA; all-zero slots stay empty."""
    if len(data) < SIZE:
        raise ValueError("expected >= %d bytes, got %d" % (SIZE, len(data)))
    buf = bytearray(data[:SIZE])
    for i, b in enumerate(BASES):
        slot = bytes(buf[b:b + SLOT_LEN])
        if any(slot):
            buf[b] = i + 1
            struct.pack_into("<H", buf, b + 0x13C, MAGIC)
        else:
            buf[b] = 0
            struct.pack_into("<H", buf, b + 0x13C, 0)
    return bytes(buf)


def main(argv: list) -> int:
    if len(argv) == 4 and argv[1] == "--fix":
        with open(argv[2], "rb") as f:
            fixed = fix_image(f.read())
        with open(argv[3], "wb") as f:
            f.write(fixed)
        print("wrote %s" % argv[3])
        return 0
    if len(argv) < 2 or argv[1] in ("-h", "--help"):
        print(__doc__.strip().splitlines()[-3:])
        print("run: python3 parse_save.py <file> [more ...] | --fix <in> <out>")
        return 1 if len(argv) < 2 else 0
    out = []
    for path in argv[1:]:
        with open(path, "rb") as f:
            out.append(parse_image(f.read(), path))
    print(json.dumps(out[0] if len(out) == 1 else out, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
