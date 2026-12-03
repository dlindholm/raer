#!/usr/bin/env python3
"""
Stream SAS7BDAT to Parquet using polars-readstat.
"""
import sys
import argparse
from polars_readstat import scan_readstat

def main():
    parser = argparse.ArgumentParser(
        description="Stream SAS7BDAT to Parquet using polars-readstat"
    )
    parser.add_argument("input", help="Path to input .sas7bdat file")
    parser.add_argument("output", help="Path to output .parquet file")
    parser.add_argument(
        "--preserve-order", 
        action="store_true", 
        help="Maintain the original row order"
    )
    
    args = parser.parse_args()
    
    print(f"Streaming {args.input} -> {args.output}...")
    try:
        lf = scan_readstat(args.input, preserve_order=args.preserve_order)
        lf.sink_parquet(args.output)
        print("Done.")
    except Exception as e:
        sys.stderr.write(f"Error converting file: {e}\n")
        sys.exit(1)

if __name__ == "__main__":
    main()