# Prodigy InfoTech — Simple Image Encryption Tool (Educational)

A minimal, **reversible** image encryptor using pixel manipulation (deterministic shuffle) and a simple XOR keystream derived from a password.

> ⚠️ **For learning only** — This is *not* cryptographically secure. Do not use for sensitive data.

## Features
- Encrypt & decrypt any PNG/JPG image
- Deterministic pixel shuffle based on your password
- XOR keystream applied to every byte (including alpha)
- Cross-platform (Python 3.8+)

## Setup (VS Code Friendly)
1. **Clone / unzip** this repo.
2. Open folder in **VS Code**.
3. Create a virtual environment (optional but recommended):
   ```bash
   python -m venv .venv
   # Activate it:
   # Windows (PowerShell)
   .\.venv\Scripts\Activate.ps1
   # macOS/Linux
   source .venv/bin/activate
   ```
4. Install dependency:
   ```bash
   pip install pillow numpy
   ```

## Usage
```bash
# Encrypt
python imgcrypt.py encrypt -i demo_input.png -o demo_encrypted.png -p "mysecret"

# Decrypt
python imgcrypt.py decrypt -i demo_encrypted.png -o demo_decrypted.png -p "mysecret"
```

> The **same password** must be used for decryption.

## How It Works (High-Level)
1. Derive a deterministic seed from your password using SHA-256.
2. Create a pixel index permutation with `random.shuffle`.
3. **Encrypt**: shuffle pixels → XOR all bytes with a PRNG keystream.
4. **Decrypt**: XOR all bytes with the same keystream → unshuffle using the inverse permutation.

## Notes
- Input images are converted to RGBA internally.
- Different passwords produce different results.
- If you use the **wrong password**, the decrypted image will look like noise.

## License
MIT

Intern Details
Avishka Garud
Cybersecurity Intern @ Prodigy InfoTech
#Task4
