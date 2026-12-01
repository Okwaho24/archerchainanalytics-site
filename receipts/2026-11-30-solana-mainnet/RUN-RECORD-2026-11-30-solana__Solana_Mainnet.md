# Alētheia Array™ — Official Service Run Record

**Archer Chain Analytics — Internal Record**

| Field | Value |
|---|---|
| Record ID | `ACA-RUN-2026-11-30-solana__Solana_Mainnet` |
| Data Ingestion Device (DID) | `solana__Solana_Mainnet` |
| Chain | Solana Mainnet (`mainnet-beta`) |
| Driver | `solana` |
| Network identity pin | `5eykt4UsFv8P8NJdTREpY1vzqKqZKvdpKuc147dw2N9d` |
| Buyer reference | `ACA-INTERNAL-SERVICE-RUN` (internal service run) |
| Unit runtime version | `1.1.0` |
| Record compiled (UTC) | 2026-11-30T23:19:46Z |
| Status at time of record | **Prepared, passed Gate 4, bound to the ledger, ready to start.** The DID has not been started yet. |

---

## 1. Source of record

| Item | Value |
|---|---|
| Repository | `https://github.com/Okwaho24/aletheia-array.git` |
| Commit | `87afb964516b5c47411bd30e58834ca84bfcf226` |
| Commit date | 2026-11-25T03:11:04-05:00 |
| Commit subject | live-gate4: publish result to job summary instead of artifact upload |
| Working tree | Clean (no local modifications) |
| Checkout | Fresh clone into `~/aletheia-array` |

## 2. Execution environment

| Item | Value |
|---|---|
| OS | Linux 7.0.0-44-generic x86_64 |
| Python | 3.12.3 (run in isolated mode `-I`) |
| Run directory | `~/aletheia-run` |

## 3. Inputs and tools (SHA-256)

| File | SHA-256 |
|---|---|
| `catalogue-2026-11-17.csv` | `b1ebb9e4d314dad0df2e504981f6afba5c652a6803907976b061a107fdbb78dd` |
| `config/nonevm-endpoints.candidates.json` | `b2d05584b29262a50025f6d8eab31b848b6420f27f5049a3ec06e5b6435e7320` |
| `scripts/gate4_lite_nonevm.py` | `fed35d214229aa47c5af3515a5e6cb245c4c5273076587d6bbcb2aff378bd50c` |
| `factory/bind_units.py` | `bd5d3eb7ecccc8993806356fc5f27500176be0ba13883f0667a125ae594676a2` |

The catalogue entry for this DID reads:

```
DeviceID,Family,ChainName,ChainId,Network,Status,Priority,ConfigPath,Gate4Verdict,Evidence,Driver,IdentityPin
solana__Solana_Mainnet,solana,Solana Mainnet,mainnet-beta,mainnet,active,Medium,mesh-nodes/solana/SolanaMainnet/node-config.json,PASS,CONFIRMED 2026-11-11,solana,5eykt4UsFv8P8NJdTREpY1vzqKqZKvdpKuc147dw2N9d
```

## 4. Procedure executed

```bash
mkdir -p ~/aletheia-run
cd ~ && { git -C aletheia-array pull --ff-only || git clone https://github.com/Okwaho24/aletheia-array.git; }
cd ~/aletheia-array && git log --oneline | head -1
python3 -I scripts/gate4_lite_nonevm.py catalogue-2026-11-17.csv --endpoints config/nonevm-endpoints.candidates.json --only solana__Solana_Mainnet --out ~/aletheia-run/gate_sol.csv
python3 -I factory/bind_units.py --device solana__Solana_Mainnet --buyer-ref ACA-INTERNAL-SERVICE-RUN --catalogue catalogue-2026-11-17.csv --gate4 ~/aletheia-run/gate_sol.csv --ledger ~/aletheia-run/internal-ledger.sqlite --out ~/aletheia-run/packages
```

## 5. Results

### 5.1 Gate 4 (non-EVM lite): **PASS**

Exit code 0. Output: `checked=1 PASS=1`.

| Field | Value |
|---|---|
| Verdict | **PASS** |
| Primary endpoint | `https://api.mainnet-beta.solana.com` |
| Secondary endpoint | `https://solana-rpc.publicnode.com` |
| Observed height | 475,944,264 |
| Detail | `no-tx_count` |
| Checked (UTC) | 2026-11-30T23:19:05Z |

### 5.2 Binding: **BOUND**

Exit code 0. Output:
`BOUND solana__Solana_Mainnet -> /home/god/aletheia-run/packages/solana__Solana_Mainnet (package sha256 3640f36c2f2b491bee65ea3f8ff5152c73d37a03f9006ae7314eb4c8bc857429)`

Internal ledger entry (`allocations` table):

| device_id | buyer_ref | allocated_utc | unit_version | package_sha256 |
|---|---|---|---|---|
| `solana__Solana_Mainnet` | `ACA-INTERNAL-SERVICE-RUN` | 2026-11-30T23:19:09Z | 1.1.0 | `3640f36c2f2b491bee65ea3f8ff5152c73d37a03f9006ae7314eb4c8bc857429` |

### 5.3 Package integrity: **VERIFIED**

`sha256sum -c SHA256SUMS` returned OK for all 5 files. The package SHA-256 is the hash of `SHA256SUMS`.

| Package file | SHA-256 |
|---|---|
| `README.txt` | `3e6600f6f27c9a6bb13adc98e67b20d80c4460a30cabf912ea3bbbe2b4e968e0` |
| `aletheia_attest.py` | `ea9d15188ee4c5eea4da48d25c4afca17c0e5daf7f67c722fa398383829e0264` |
| `aletheia_chains.py` | `4609d17d913eca6c2a6c06cc4377df49f8ed34c50799f2123c1cc97b57ba6a73` |
| `aletheia_unit.py` | `8874385565f65f2bdff53aa3cb72089a01111691a4f15729976c643dc67c6083` |
| `unit-config.json` | `536d7490c1ea80b6b50f026c28a1d3b7d8c87cee02c1fc2145c41faa534d9a8c` |
| `SHA256SUMS` (package hash) | `3640f36c2f2b491bee65ea3f8ff5152c73d37a03f9006ae7314eb4c8bc857429` |

Unit configuration as bound: identity pin `5eykt4Us…dw2N9d`, endpoints as in 5.1, `poll_seconds` 6, `start_block` null (starts at the chain tip), no watch addresses, output `records.jsonl`, state `state.json`.

### 5.4 Run artifacts (SHA-256)

| File | SHA-256 |
|---|---|
| `~/aletheia-run/gate_sol.csv` | `d561af9592022756f8d719a1710ba662a35750d61657c129cef85c244be2fb61` |
| `~/aletheia-run/internal-ledger.sqlite` | `7af72c37f86a91c3d59bc8026004ecb49547aee145c2932d84830d87545b78d6` |

## 6. How to verify this record

```bash
cd ~/aletheia-array && git rev-parse HEAD && sha256sum catalogue-2026-11-17.csv config/nonevm-endpoints.candidates.json scripts/gate4_lite_nonevm.py factory/bind_units.py
```

```bash
cd ~/aletheia-run && sha256sum gate_sol.csv internal-ledger.sqlite && cd packages/solana__Solana_Mainnet && sha256sum -c SHA256SUMS && sha256sum SHA256SUMS
```

Every value must match the tables above. The ledger hash changes once the ledger has another write, such as a later allocation.

---

## 7. Addendum: live recording

**Status: COMPLETE.** Neil ordered the DID started and later stopped, both on 2026-11-30. The run recorded 533 blocks, and all verifications passed. The status at time of record in the header table above describes the state before this addendum.

| Field | Value |
|---|---|
| Unit started (UTC) | 2026-11-30T23:28:53Z (PID 66698, detached, log `unit.log`) |
| Run location | `~/aletheia-run/packages/solana__Solana_Mainnet` (bound package, unmodified) |
| First block recorded (block / hash) | 475,947,022 / `8k8khu3QA2u49Z43qgNeGqsj5cN54WgUfhM4BbsWtHwK` (observed 2026-11-30T23:28:54Z) |
| Attestation key ID | `057dae249d3162bb` (Ed25519; private key `attest.key`, mode 600) |
| Attestation public key (`attest.key.pub`) SHA-256 | `160118927e73b1c0d401a79d0ca6a991d6f955a328fedf190107dd1e1195520e` |
| Checkpoint 1 | 2026-11-30T23:29:38Z, covers 116 records, Merkle root `a59b5fb08402123c…`, checkpoint hash `1f631a1d08e54110edf6b1b8f69b012025c239cd8937da7b271ffc13e7773a76` |
| Checkpoint schedule | Every 600 s while the unit runs (detached loop PID 66752, log `checkpoint.log`) |
| Verification at 43 s | `--verify`: 115 records, hash chain and block continuity intact. `attest verify`: 116 records, 1 checkpoint verified. 0 errors in `unit.log` |
| Checkpoint 2 (final) | 2026-11-30T23:32:05Z, covers 533 records, Merkle root `57b77d5f40a972c4ff728c980a1b7a38f843c5fbb7c46230db71eab0d350d254`, checkpoint hash `2f0f85dbca6dbaa1c53b015fe70b458157e6a95cce53fae00968a31d1a579fd7` |
| Checkpoints taken (count / last UTC) | 2 / 2026-11-30T23:32:05Z (taken at start and at close; the run ended before the first 10-minute timed checkpoint) |
| Unit stopped (UTC) | Stop signal (SIGTERM) sent 2026-11-30T23:31:5x. The unit exited cleanly and logged `filed 533 records` |
| Last block recorded (block / hash) | 475,947,558 / `FnTYtWftkgnY2EMokWSJ6K7fjXiiCSCJPDh8i1ZQMJF5` (observed 2026-11-30T23:31:49Z) |
| Coverage | Blocks 475,947,022 → 475,947,558: a span of 537 slots, 533 records. The 4 slots with no block (skipped by the chain) have no record, as designed, and parent-hash continuity is unbroken across them |
| Recording duration | About 2 min 56 s (first record observed 23:28:54Z, last 23:31:49Z) |
| `records.jsonl` SHA-256 at close | `758926b653ebd9c93bce55510bd387638cf264c4258e2dd76df93f006332d8e3` |
| `checkpoints.jsonl` SHA-256 at close | `7f76b1595c90daf2a93b2465d02805e6c3cfce366da426fad65f8e6118e74a61` |
| `state.json` SHA-256 at close | `758192871c888e923992d28f83475290e6362fa583682a0dbc5ec172de0d33b5` |
| `unit.log` SHA-256 at close | `a27d068feffe86faf94ce28213e6de62e0feb5186967f4a8e08e790bc1022273` |
| `aletheia_unit.py --verify records.jsonl` result | **OK**: 533 records, hash chain and block continuity intact |
| `aletheia_attest.py verify` result (private key) | **OK**: 533 records, 2 checkpoints verified, 0 unattested records |
| `aletheia_attest.py verify` result (public key only, auditor mode) | **OK**: 533 records, 2 checkpoints verified, 0 unattested records |
| Package integrity at close | `sha256sum -c SHA256SUMS`: all 5 files OK. The package was not modified |
| Errors in `unit.log` | 0 |
| Incidents (halts, continuity breaks, restarts) | **None** affecting the recording. Operator note: the first stop command also matched its own shell and ended early. It stopped only the checkpoint timer loop (PID 66752), which had not fired yet. The unit kept recording until it was stopped separately. No data was affected |

**Audit bundle:** give an auditor `attest.key.pub`, `records.jsonl` and `checkpoints.jsonl`, and they can run the public-key-only verify above. Keep `attest.key` private and backed up.

### 7.1 Note: independent test of "UNIT-007" (2026-11-30)

An independent tester reported that the Solana unit checks the genesis hash `5eykt4Us…`, which matches this binding, and that it records live mainnet. They also reported a defect: the endpoints drop connections that send the User-Agent `AletheiaListener/1.0 (+archerchainanalytics.com)` from Python.

That string does not appear in this package or in the repository at commit `87afb96`. This package sends `AletheiaUnit/1.1.0` on every request (`aletheia_unit.py:169`, `aletheia_chains.py:96,100`). A 45-second run of an unmodified scratch copy of this package recorded 93 blocks (475,946,081 → 475,946,173), passed `--verify`, and logged no connection errors. The defect belongs to a separate, older build tree and does not affect this DID.

---

*Compiled for Archer Chain Analytics from the run's own command output and on-disk hashes, 2026-11-30.*
