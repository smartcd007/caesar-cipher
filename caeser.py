

import argparse
import sys
from typing import Optional

ALPHABET_SIZE = 26


# ---------- Logo ----------
def show_logo() -> None:
    logo = r"""
  ####################################################
  #                                                  #
  #                  CAESER CIPHER                   #
  #           Encrypt | Decrypt | Bruteforce         #
  #                                                  #
  ####################################################
    """
    print(logo)


# ---------- core cipher logic ----------
def normalize_shift(shift: int) -> int:
    """Normalize any integer to 0..25."""
    return shift % ALPHABET_SIZE


def shift_char(ch: str, shift: int) -> str:
    """Shift a single character by 'shift' positions, preserving case.
    Non-letters are returned unchanged.
    """
    if "A" <= ch <= "Z":
        base = ord("A")
        return chr((ord(ch) - base + shift) % ALPHABET_SIZE + base)
    if "a" <= ch <= "z":
        base = ord("a")
        return chr((ord(ch) - base + shift) % ALPHABET_SIZE + base)
    return ch  # punctuation/space/emoji unchanged


def caesar_encrypt(text: str, shift: int) -> str:
    s = normalize_shift(shift)
    return "".join(shift_char(c, s) for c in text)


def caesar_decrypt(text: str, shift: int) -> str:
    # decryption is encryption with negative shift
    return caesar_encrypt(text, -shift)


def caesar_bruteforce(text: str) -> str:
    lines = []
    for s in range(ALPHABET_SIZE):
        lines.append(f"shift {s:2d}: {caesar_decrypt(text, s)}")
    return "\n".join(lines)


# ---------- I/O helpers ----------
def read_text(text_arg: Optional[str], input_path: Optional[str]) -> str:
    if text_arg is not None:
        return text_arg
    if input_path:
        try:
            with open(input_path, "r", encoding="utf-8") as f:
                return f.read()
        except FileNotFoundError:
            sys.exit(f"Input file not found: {input_path}")
    # interactive fallback
    return input("Enter your message: ")


def write_output(result: str, output_path: Optional[str]) -> None:
    if output_path:
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(result)
        print(f"✅ Wrote output to {output_path}")
    else:
        print(result)


# ---------- CLI parser ----------
def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="Caeser Cipher: encrypt, decrypt, or brute-force.",
        epilog="Tip: run without flags to use interactive mode.",
    )
    p.add_argument(
        "-m",
        "--mode",
        choices=["encrypt", "decrypt", "bruteforce"],
        help="Operation mode.",
    )
    p.add_argument(
        "-s",
        "--shift",
        type=int,
        help="Shift amount (integer). Required for encrypt/decrypt.",
    )
    p.add_argument("-t", "--text", help="Text to process.")
    p.add_argument("-i", "--input", help="Read text from file.")
    p.add_argument("-o", "--output", help="Write result to file.")
    return p


# ---------- Interactive menu ----------
def interactive() -> None:
    show_logo()
    print("=== Interactive mode ===")
    while True:
        mode = input(
            "Choose mode [e]ncrypt, [d]ecrypt, [b]rute-force, [q]uit: "
        ).strip().lower()
        if mode == "q":
            print("Bye! 👋")
            return
        if mode not in {"e", "d", "b"}:
            print("Invalid choice.")
            continue

        if mode in {"e", "d"}:
            # ask for text and shift
            text = input("Enter your message: ")
            try:
                shift = int(input("Enter shift (e.g., 3): ").strip())
            except ValueError:
                print("Shift must be an integer.")
                continue
            if mode == "e":
                print("\nResult:")
                print(caesar_encrypt(text, shift))
            else:
                print("\nResult:")
                print(caesar_decrypt(text, shift))
        else:
            text = input("Enter ciphertext to brute-force: ")
            print("\nAll possibilities:")
            print(caesar_bruteforce(text))
        print("\n---\n")


# ---------- Main program ----------
def main(argv=None) -> None:
    parser = build_parser()
    args = parser.parse_args(argv)

    # If no mode provided, fall back to interactive menu
    if not args.mode:
        interactive()
        return

    # Non-interactive CLI flow (still show logo)
    show_logo()
    text = read_text(args.text, args.input)

    if args.mode in {"encrypt", "decrypt"}:
        if args.shift is None:
            parser.error("--shift is required for encrypt/decrypt")
        if args.mode == "encrypt":
            result = caesar_encrypt(text, args.shift)
        else:
            result = caesar_decrypt(text, args.shift)
        write_output(result, args.output)
    else:
        # bruteforce ignores shift
        result = caesar_bruteforce(text)
        write_output(result, args.output)


if __name__ == "__main__":
    main()
