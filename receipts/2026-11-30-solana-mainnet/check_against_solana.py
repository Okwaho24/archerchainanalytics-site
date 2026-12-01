#!/usr/bin/env python3
"""Check a recorded Solana block log against the public Solana chain.

Standalone and independent of the Alētheia Array code: pure Python 3.8+, standard library only.
For each recorded block it asks a Solana RPC endpoint that YOU choose for the block at that slot,
and confirms the block hash and parent hash match the record. It also checks that the records
link up (each record's parent hash equals the previous record's block hash).

Usage:
    python3 check_against_solana.py records.jsonl
    python3 check_against_solana.py records.jsonl --rpc https://your-own-solana-rpc --sample 50

Exit code 0 = every checked block matches the chain; 1 = any mismatch or error.
"""
from __future__ import annotations

import argparse
import json
import random
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

DEFAULT_RPC = "https://api.mainnet-beta.solana.com"
MAINNET_GENESIS = "5eykt4UsFv8P8NJdTREpY1vzqKqZKvdpKuc147dw2N9d"


def rpc(url: str, method: str, params: list, tries: int = 6) -> dict:
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}).encode()
    for attempt in range(tries):
        req = urllib.request.Request(url, data=body, headers={"Content-Type": "application/json", "User-Agent": "solana-log-check/1.0"})
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.load(resp)
        except urllib.error.HTTPError as exc:
            if exc.code != 429 or attempt == tries - 1:
                raise
            time.sleep(2 ** attempt)  # rate-limited: back off 1, 2, 4, 8, 16 s
    raise RuntimeError("unreachable")


def load(path: Path) -> list[dict]:
    with path.open(encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def check_links(records: list[dict]) -> int:
    breaks = sum(1 for a, b in zip(records, records[1:]) if b["parent_hash"] != a["block_hash"])
    print(f"Record linkage: {len(records)} records, {breaks} breaks")
    return breaks


def check_complete(url: str, records: list[dict]) -> int:
    """Ask the chain which slots in the recorded range produced blocks; compare to the log."""
    first, last = records[0]["block_number"], records[-1]["block_number"]
    on_chain = set(rpc(url, "getBlocks", [first, last]).get("result") or [])
    recorded = {r["block_number"] for r in records}
    missing, extra = sorted(on_chain - recorded), sorted(recorded - on_chain)
    skipped = (last - first + 1) - len(on_chain)
    print(f"Completeness: chain has {len(on_chain)} blocks in slots {first}-{last} "
          f"({skipped} skipped by Solana); log has {len(recorded)}; missing {missing or 'none'}; extra {extra or 'none'}")
    return len(missing) + len(extra)


def check_chain(url: str, records: list[dict], delay: float) -> int:
    bad = 0
    for r in records:
        opts = {"transactionDetails": "none", "rewards": False, "maxSupportedTransactionVersion": 0}
        try:
            block = rpc(url, "getBlock", [r["block_number"], opts]).get("result") or {}
        except OSError as exc:
            print(f"  slot {r['block_number']}: ERROR {exc}")
            bad += 1
            continue
        ok = block.get("blockhash") == r["block_hash"] and block.get("previousBlockhash") == r["parent_hash"]
        bad += 0 if ok else 1
        print(f"  slot {r['block_number']}: {'MATCH' if ok else 'MISMATCH'}")
        time.sleep(delay)
    return bad


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("records", type=Path)
    ap.add_argument("--rpc", default=DEFAULT_RPC, help="Solana RPC endpoint you trust (default: %(default)s)")
    ap.add_argument("--sample", type=int, default=0, help="check N records spread across the log (0 = all)")
    ap.add_argument("--delay", type=float, default=1.0, help="seconds between requests (public endpoints rate-limit)")
    a = ap.parse_args()

    records = load(a.records)
    genesis = rpc(a.rpc, "getGenesisHash", []).get("result")
    print(f"Endpoint {a.rpc} genesis: {genesis} ({'Solana mainnet' if genesis == MAINNET_GENESIS else 'NOT mainnet'})")
    pinned = {r.get("chain_id") for r in records}
    print(f"Records pinned to: {', '.join(sorted(map(str, pinned)))}")

    bad = check_links(records)
    bad += check_complete(a.rpc, records)
    todo = records
    if a.sample and a.sample < len(records):
        idx = sorted({0, len(records) - 1} | set(random.Random(0).sample(range(len(records)), a.sample - 2)))
        todo = [records[i] for i in idx]
    print(f"Checking {len(todo)} of {len(records)} blocks against the chain:")
    bad += check_chain(a.rpc, todo, a.delay)
    bad += 0 if genesis == MAINNET_GENESIS and pinned == {MAINNET_GENESIS} else 1

    print("RESULT: ALL MATCH" if bad == 0 else f"RESULT: {bad} PROBLEM(S)")
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
