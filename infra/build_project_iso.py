#!/usr/bin/env python3
"""Package the latest public project into a read-only guest transfer ISO."""
import argparse
import io
from pathlib import Path

import pycdlib
from build_seed import payload


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    if args.output.exists():
        parser.error("Refusing to overwrite an existing ISO")
    archive = payload()
    iso = pycdlib.PyCdlib()
    iso.new(interchange_level=3, joliet=3, rock_ridge="1.09", vol_ident="LABPROJECT")
    iso.add_fp(io.BytesIO(archive), len(archive), iso_path="/PROJECT.TGZ;1", rr_name="project.tar.gz", joliet_path="/project.tar.gz")
    iso.write(str(args.output))
    iso.close()
    print("Created a read-only public-project transfer ISO; no credentials or real evidence included.")


if __name__ == "__main__":
    main()
