#!/usr/bin/env python3
"""
Simple Image Encryptor/Decryptor using pixel manipulation + XOR stream.
- Deterministic pixel shuffle using password-derived seed
- XOR keystream over byte data
This is NOT cryptographically secure; it's for educational purposes.
Usage:
  python imgcrypt.py encrypt -i input.png -o output.enc.png -p "password"
  python imgcrypt.py decrypt -i output.enc.png -o restored.png -p "password"
"""
import argparse, hashlib, random
from PIL import Image
import numpy as np

def seed_from_password(password: str) -> int:
    h = hashlib.sha256(password.encode("utf-8")).hexdigest()
    return int(h[:16], 16)  # 64-bit seed from first 16 hex chars

def make_permutation(n_pixels: int, seed: int):
    rng = random.Random(seed)
    idx = list(range(n_pixels))
    rng.shuffle(idx)
    inv = [0]*n_pixels
    for i, p in enumerate(idx):
        inv[p] = i
    return idx, inv

def keystream(num_bytes: int, seed: int):
    # Simple PRNG-based keystream using Python's random with a different salt
    rng = random.Random(seed ^ 0xA5A5A5A5A5A5A5A5)
    # generate bytes 0..255
    for _ in range(num_bytes):
        yield rng.randrange(0, 256)

def encrypt_image(img: Image.Image, password: str) -> Image.Image:
    img = img.convert("RGBA")
    data = np.array(img)  # (H,W,4), dtype=uint8
    h, w, c = data.shape
    n_pixels = h*w

    # 1) Shuffle pixels deterministically
    seed = seed_from_password(password)
    perm, _ = make_permutation(n_pixels, seed)
    flat = data.reshape(-1, c)
    shuffled = flat[perm]

    # 2) XOR keystream over all bytes (including alpha)
    stream = np.fromiter(keystream(shuffled.size, seed), dtype=np.uint8, count=shuffled.size)
    out = np.bitwise_xor(shuffled.reshape(-1), stream).reshape(shuffled.shape)

    enc = out.reshape(h, w, c).astype(np.uint8)
    return Image.fromarray(enc, mode="RGBA")

def decrypt_image(img: Image.Image, password: str) -> Image.Image:
    img = img.convert("RGBA")
    data = np.array(img)  # (H,W,4)
    h, w, c = data.shape
    n_pixels = h*w

    seed = seed_from_password(password)
    _, inv = make_permutation(n_pixels, seed)

    # 1) XOR same keystream to reverse
    flat = data.reshape(-1, c)
    stream = np.fromiter(keystream(flat.size, seed), dtype=np.uint8, count=flat.size)
    unxored = np.bitwise_xor(flat.reshape(-1), stream).reshape(flat.shape)

    # 2) Unshuffle pixels using inverse permutation
    restored = np.empty_like(unxored)
    restored[inv] = unxored

    dec = restored.reshape(h, w, c).astype(np.uint8)
    return Image.fromarray(dec, mode="RGBA")

def main():
    parser = argparse.ArgumentParser(description="Simple image encrypt/decrypt tool (educational)")
    parser.add_argument("mode", choices=["encrypt", "decrypt"], help="Operation mode")
    parser.add_argument("-i", "--input", required=True, help="Input image path")
    parser.add_argument("-o", "--output", required=True, help="Output image path")
    parser.add_argument("-p", "--password", required=True, help="Password/Key")
    args = parser.parse_args()

    img = Image.open(args.input)

    if args.mode == "encrypt":
        out = encrypt_image(img, args.password)
    else:
        out = decrypt_image(img, args.password)

    out.save(args.output)
    print(f"Saved: {args.output}")

if __name__ == "__main__":
    main()
