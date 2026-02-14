import sys
import argparse
from ip import IP

parser = argparse.ArgumentParser()
parser.add_argument('address')
args = parser.parse_args()


try:
    ip = IP(args.address)
    print(ip)
except ValueError as e:
    print(f"Error: {e}")
    sys.exit(1)