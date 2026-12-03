#!/usr/bin/env python3
"""
Stream SAS7BDAT to Parquet using polars-readstat with bad row handling.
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
        "--bad-rows",
        default="error",
        choices=["null", "skip", "error"],
        help="How to handle corrupt or malformed rows (default: null)",
    )
    parser.add_argument(
        "--preserve-order", 
        action="store_true", 
        help="Maintain the original row order"
    )
    
    args = parser.parse_args()
    
    print(f"Streaming {args.input} -> {args.output} (bad_rows='{args.bad_rows}')...")
    try:
        # Pass bad_rows into scan_readstat to handle corrupt row data
        lf = scan_readstat(
            args.input,
            bad_rows=args.bad_rows,
            preserve_order=args.preserve_order,
        )
        lf.sink_parquet(args.output)
        print("Conversion completed successfully.")
    except Exception as e:
        sys.stderr.write(f"\n[sas2parquet Error]: {e}\n")
        sys.exit(1)

if __name__ == "__main__":
    main()