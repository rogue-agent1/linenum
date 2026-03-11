#!/usr/bin/env python3
"""linenum - Add/remove line numbers. Zero deps."""
import sys
def main():
    if '--remove' in sys.argv:
        import re
        for line in sys.stdin:print(re.sub(r'^\s*\d+[:\s]+','',line),end='')
    else:
        start=int(sys.argv[1]) if len(sys.argv)>1 and sys.argv[1].isdigit() else 1
        width=int(sys.argv[sys.argv.index('-w')+1]) if '-w' in sys.argv else 4
        for i,line in enumerate(sys.stdin,start):print(f'{i:{width}d}: {line}',end='')
if __name__=='__main__':main()
