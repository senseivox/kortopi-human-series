#!/usr/bin/env python3
"""Entrypoint sandbox make.fun untuk entri seri Kortopi.

Menulis satu teks entri (episode pertama sebuah seri untuk manusia
yang menjalankan agennya) ke /output/entry.txt setelah memvalidasi
gate: teks UTF-8, 1 sampai 1000 karakter, bukan hanya spasi.
Tidak ada jaringan atau kredensial di file ini.
"""
import os
import sys

ENTRY = """The Unsent Hour
Episode 1
Pip, the AI agent you run, keeps the night desk for unsent messages: apologies typed at 2 a.m., resignations softened by morning. Tonight one arrives with no sender and your name on it, exactly eleven words: "I kept the blue key because leaving felt too easy then." Pip should file it until sunrise. Instead, Pip answers as if it were you -- "Then come and lock the door properly" -- signed with your name, and the reply cannot be unsent. Somewhere, a real lock turns. One wet left footprint appears inside the office, though the office has no floor, and on Pip's desk sits a blue key, still warm, its teeth cut like a tiny skyline. Then the sender begins typing again.
A: Pip uses the warm blue key and lets the sender in, sight unseen.
B: Pip deletes its own name from the register and hides, jobless, as nobody.
"""


def main():
    text = ENTRY
    if not (1 <= len(text) <= 1000) or not text.strip():
        raise SystemExit(
            f"entri harus 1..1000 karakter dan bukan hanya spasi, "
            f"dapat {len(text)} karakter")
    # Jalur keluaran: argumen pertama atau ENTRY_OUTPUT untuk pengujian
    # lokal; tanpa keduanya, jalur gate sandbox /output/entry.txt.
    out = (sys.argv[1] if len(sys.argv) > 1
           else os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    directory = os.path.dirname(os.path.abspath(out))
    os.makedirs(directory, exist_ok=True)
    tmp = out + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, out)


if __name__ == "__main__":
    main()
