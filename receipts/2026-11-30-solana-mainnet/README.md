# Receipts: Alētheia Array™ Solana DID verified run, 2026-11-30

This bundle lets anyone check the claims about this run **without access to Archer Chain Analytics' source code or systems.** None of the Alētheia Array source code is included.

## What's here

| File | What it is |
|---|---|
| `RUN-RECORD-2026-11-30-solana__Solana_Mainnet.md` (+ `.sha256`) | The official run record. Seal: `e6302fcb…bdb2e6326` |
| `COUNTERSIGN-2026-11-30-solana__Solana_Mainnet.md` (+ `.sha256`) | The independent tester's VERIFIED call. Seal: `8da40b0a…fc83f5c3` |
| `records.jsonl` | The 533 recorded Solana mainnet blocks, one JSON record per block |
| `checkpoints.jsonl` | The 2 Ed25519-signed Merkle checkpoints covering every record |
| `attest.key.pub` | The public key the checkpoints were signed with (key ID `057dae249d3162bb`) |
| `check_against_solana.py` | A standalone checker (standard-library Python 3.8+), separate from the Alētheia code |

## Check it yourself (about two minutes)

**1. The seals are intact:**

```bash
sha256sum -c RUN-RECORD-2026-11-30-solana__Solana_Mainnet.md.sha256 COUNTERSIGN-2026-11-30-solana__Solana_Mainnet.md.sha256
```

**2. The recorded blocks are real Solana mainnet blocks.** Use any Solana RPC endpoint you trust:

```bash
python3 check_against_solana.py records.jsonl --sample 25
```

```bash
python3 check_against_solana.py records.jsonl --rpc https://YOUR-OWN-SOLANA-RPC
```

The second command checks every block, so use your own endpoint for it; public ones rate-limit.

The checker confirms four things:
- The endpoint is Solana mainnet (genesis `5eykt4UsFv8P8NJdTREpY1vzqKqZKvdpKuc147dw2N9d`).
- Every record links to the one before it.
- **Completeness:** the chain itself has exactly the blocks in the log for that slot range, with no blocks missing and none extra.
- Each checked block's hash and parent hash match what the chain reports.

Result from Archer Chain Analytics' run of this checker (2026-11-30, `api.mainnet-beta.solana.com`):

```
Record linkage: 533 records, 0 breaks
Completeness: chain has 533 blocks in slots 475947022-475947558 (4 skipped by Solana); log has 533; missing none; extra none
Checking 25 of 533 blocks against the chain: 25 MATCH
RESULT: ALL MATCH
```

The block hashes come from Solana itself, so nobody, including Archer Chain Analytics, could have invented them. Once these blocks are gone from public endpoints, use an archive-capable RPC or a block explorer.

## File hashes

```
758926b653ebd9c93bce55510bd387638cf264c4258e2dd76df93f006332d8e3  records.jsonl
7f76b1595c90daf2a93b2465d02805e6c3cfce366da426fad65f8e6118e74a61  checkpoints.jsonl
160118927e73b1c0d401a79d0ca6a991d6f955a328fedf190107dd1e1195520e  attest.key.pub
```

These match the hashes listed in the sealed run record.
