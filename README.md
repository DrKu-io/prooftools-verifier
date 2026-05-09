# ProofTools Verifier

ProofTools Verifier is a small open-source utility for independently verifying SHA-256 file hashes shown in ProofTools.io proof certificates, verification pages, evidence packs, and proof records.

## What it does

This verifier calculates the SHA-256 hash of a local file and optionally compares it with an expected SHA-256 hash.

## Usage

Calculate a file hash:

```bash
python verify_sha256.py document.pdf
