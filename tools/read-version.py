"""Print the game version (e.g. 18.13.2091) stored in the VersionSO asset.

Usage: python read-version.py <path to Zeepkist_Data/sharedassets0.assets>

VersionScriptableObject (Zeepkist.dll) serializes as:
    MonoBehaviour header, then int version, long patch, int build, ...
The build has no type trees, so the fields are read from the raw bytes.
"""
import struct
import sys

import UnityPy

ASSET_NAME = "VersionSO"


def read_version(path: str) -> str:
    env = UnityPy.load(path)
    for obj in env.objects:
        if obj.type.name != "MonoBehaviour":
            continue
        raw = obj.get_raw_data()
        # m_GameObject PPtr (12) + m_Enabled (4, aligned) + m_Script PPtr (12)
        off = 28
        (name_len,) = struct.unpack_from("<i", raw, off)
        off += 4
        if name_len != len(ASSET_NAME) or raw[off:off + name_len] != ASSET_NAME.encode():
            continue
        off += (name_len + 3) & ~3
        version, patch, build = struct.unpack_from("<iqi", raw, off)
        if version <= 0 or patch < 0 or build <= 0:
            sys.exit(f"{ASSET_NAME} has implausible values: {version}.{patch}.{build}")
        return f"{version}.{patch}.{build}"
    sys.exit(f"{ASSET_NAME} not found in {path}")


if __name__ == "__main__":
    print(read_version(sys.argv[1]))
