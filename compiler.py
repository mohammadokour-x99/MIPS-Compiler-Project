import argparse
import sys
from parser import parse
from codegen import CodeGenerator

def main():
    ap = argparse.ArgumentParser(description="Simple integer-to-MIPS compiler (baseline)")
    ap.add_argument("input", help="source .txt file")
    ap.add_argument("-o", "--output", default="output.asm", help="output .asm file")
    ap.add_argument("--opt", choices=["none"], default="none",
                    help="Part 1 supports the unoptimized baseline only")
    args = ap.parse_args()
    try:
        with open(args.input, encoding="utf-8") as f:
            source = f.read()
        tree = parse(source)
        assembly = CodeGenerator(tree).generate()
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(assembly)
        print(f"Compilation successful: {args.output}")
    except (SyntaxError, ValueError, OSError) as e:
        print(f"Compilation error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
