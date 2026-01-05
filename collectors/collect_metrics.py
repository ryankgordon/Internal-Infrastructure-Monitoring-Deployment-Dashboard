#!/usr/bin/env python3

import os

def main():
    hostname = os.uname().nodename
    print(f"Collecting metrics for: {hostname}")

if __name__ == "__main__":
    main()
