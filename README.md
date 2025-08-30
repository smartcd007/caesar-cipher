# Caesar Cipher (Python)

A polished command-line Caesar Cipher with:

- Encrypt / Decrypt
- **Brute-force** (show all 26 shifts)
- Works via **interactive prompts** or **CLI flags** (argparse)
- Preserves case; keeps spaces/punctuation unchanged

## Quick Start

```bash
python3 caesar.py
```

CLI Examples

# Encrypt (shift 3)

python3 caesar.py -m encrypt -s 3 -t "HELLO, World!"

# Decrypt (shift 3)

python3 caesar.py -m decrypt -s 3 -t "KHOOR, Zruog!"

# Brute-force (try all 26)

python3 caesar.py -m bruteforce -t "KHOOR, Zruog!"

File I/O

# Encrypt file input.txt -> output.txt with shift 5

python3 caesar.py -m encrypt -s 5 -i input.txt -o output.txt
