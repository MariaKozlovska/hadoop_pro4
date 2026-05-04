#!/usr/bin/env python3
import sys

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue

    r, g, b = line.split(",")

    print(f"R_{r}\t1")
    print(f"G_{g}\t1")
    print(f"B_{b}\t1")
