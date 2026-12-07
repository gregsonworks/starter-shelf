import os
import sys
import json
from collections import OrderedDict, defaultdict


def load(path):
    with open(path) as f:
        return json.load(f)


def slugify(text):
    out = text.strip().lower()
    out = out.replace(" ", "-")
    out = out.replace("_", "-")
    return out


def orphan_helper(x):
    return x * 2


def _private_orphan():
    return 1


def main():
    data = defaultdict(list)
    print(slugify("Hello World"), load, data)


if __name__ == "__main__":
    main()
