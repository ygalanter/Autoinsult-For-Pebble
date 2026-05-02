#!/usr/bin/env python3
"""Patch pebblejs package resource pickles for Python 3 based Pebble tools."""

import io
import os
import pickle
import sys
import zipfile
from pathlib import Path


def _waftools_candidates():
    if os.environ.get("PEBBLE_SDK"):
        yield Path(os.environ["PEBBLE_SDK"]) / "sdk-core/pebble/common/waftools"

    pebble_home = Path(os.environ.get("PEBBLE_HOME", Path.home() / ".pebble-sdk"))
    yield pebble_home / "SDKs/current/sdk-core/pebble/common/waftools"


def _find_waftools():
    for candidate in _waftools_candidates():
        if (candidate / "resources/types/resource_object.py").exists():
            return candidate
    return None


def main():
    zip_path = Path("node_modules/pebblejs/dist.zip")
    if not zip_path.exists():
        return 0

    waftools = _find_waftools()
    if not waftools:
        print("Could not find Pebble SDK waftools for pebblejs resource patch.", file=sys.stderr)
        return 1

    sys.path.insert(0, str(waftools))

    changed = False
    entries = []

    with zipfile.ZipFile(zip_path, "r") as zin:
        for info in zin.infolist():
            data = zin.read(info.filename)

            if info.filename.endswith(".reso"):
                resource = pickle.load(io.BytesIO(data), encoding="latin1")

                if isinstance(resource.data, str):
                    resource.data = resource.data.encode("latin1")
                    changed = True

                output = io.BytesIO()
                pickle.dump(resource, output, pickle.HIGHEST_PROTOCOL)
                data = output.getvalue()

            entries.append((info, data))

    if changed:
        tmp_path = zip_path.with_suffix(".zip.tmp")
        with zipfile.ZipFile(tmp_path, "w") as zout:
            for info, data in entries:
                zout.writestr(info, data)
        tmp_path.replace(zip_path)
        print("Patched pebblejs resource archive for Python 3.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
