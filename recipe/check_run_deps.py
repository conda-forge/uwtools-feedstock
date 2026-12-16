"""
Verify that the feedstock's run requirements match those in the uwtools source recipe/meta.json.
"""

import json
import sys
from pathlib import Path

import yaml


def specs(pkgs):
    return {pkg for pkg in pkgs if pkg.split()[0] != "python"}


upstream = specs(json.loads(Path("recipe/meta.json").read_text())["packages"]["run"])
feedstock = specs(yaml.safe_load(Path("recipe.yaml").read_text())["requirements"]["run"])

if upstream != feedstock:
    for pkg in sorted(upstream - feedstock):
        print("Missing from recipe.yaml: %s" % pkg)
    for pkg in sorted(feedstock - upstream):
        print("Not in upstream meta.json: %s" % pkg)
    sys.exit(1)
print("Run requirements match upstream meta.json")
