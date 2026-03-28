#!/usr/bin/env python3
"""System environment info — OS, Python, shell, paths, env vars."""
import sys, os, platform
def cli():
    print(f"  OS: {platform.system()} {platform.release()} ({platform.machine()})")
    print(f"  Python: {sys.version.split()[0]} ({sys.executable})")
    print(f"  Node: {platform.node()}"); print(f"  User: {os.getenv('USER','?')}")
    print(f"  Shell: {os.getenv('SHELL','?')}"); print(f"  Home: {os.path.expanduser('~')}")
    print(f"  CWD: {os.getcwd()}"); print(f"  PATH entries: {len(os.getenv('PATH','').split(':'))}")
    if "--env" in sys.argv:
        for k, v in sorted(os.environ.items()): print(f"  {k}={v[:60]}")
    if "--path" in sys.argv:
        for p in os.getenv("PATH","").split(":"): print(f"  {p}")
if __name__ == "__main__": cli()
