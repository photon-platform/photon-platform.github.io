from photon_platform.publish.global_conf import *

version = ""

org = "photon-platform"
org_name = "PHOTON"

repo = "photon-platform.github.io"
repo_name = "photon-platform"

setup_globals(org, org_name, repo, repo_name)
register_sisters("publish", "clerk", "formulator", "capture", "engelbart", "nelson", org="photon-platform")

# Keep only local inventories present on disk for warning-free offline builds
from pathlib import Path
for _key in list(intersphinx_mapping.keys()):
    _entry = intersphinx_mapping[_key]
    _target = _entry[1] if isinstance(_entry, tuple) and len(_entry) >= 2 else None
    _local = _target[0] if isinstance(_target, tuple) and _target else _target
    if not (isinstance(_local, str) and Path(_local).is_file()):
        intersphinx_mapping.pop(_key, None)

html_title = "PHOTON platform"
