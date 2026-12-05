from pathlib import Path
from photon_platform.publish.global_conf import *  # noqa: F403

version = ""

org = "photon-platform"
org_name = "PHOTON platform"

repo = "photon-platform.github.io"
repo_name = "photon-platform"

setup_globals(org, org_name, repo, repo_name)
register_sisters(
    "publish",
    "clerk",
    "formulator",
    "capture",
    "engelbart",
    "nelson",
    "orders",
    org="photon-platform",
)

card_sites = {
    name: f"https://photon-platform.github.io/{name}"
    for name in ("publish", "clerk", "formulator", "capture", "engelbart", "nelson", "orders")
}

card_site_meta = {
    "publish": {
        "kinds": ["Core Tools"],
        "topics": ["Publishing", "Sphinx", "Codex"],
        "github_url": "https://github.com/photon-platform/publish",
        "project_description": (
            "Unified Sphinx publishing engine, Foundation theme, multi-track Book Codex "
            "reader, federated cards.json directories, EPUB 3, and scan curation workbench."
        ),
    },
    "clerk": {
        "kinds": ["Core Tools"],
        "topics": ["Cockpit", "CLI / TUI", "Curation"],
        "github_url": "https://github.com/photon-platform/clerk",
        "project_description": (
            "Central situational awareness CLI/TUI, clerkd web cockpit, MCP server, "
            "repo scaffolding, studio logging, release curation, and agent sync."
        ),
    },
    "capture": {
        "kinds": ["Core Tools"],
        "topics": ["Media", "CLI / TUI"],
        "github_url": "https://github.com/photon-platform/capture",
        "project_description": (
            "Screen and audio capture workflow CLI (capt) for studio sessions, "
            "demonstrations, and media processing pipelines."
        ),
    },
    "formulator": {
        "kinds": ["Core Tools"],
        "topics": ["CLI / TUI", "YAML"],
        "github_url": "https://github.com/photon-platform/formulator",
        "project_description": (
            "Dynamic Textual TUI form builder compiled directly from declarative "
            "YAML blueprints for structured data entry."
        ),
    },
    "engelbart": {
        "kinds": ["Archives"],
        "topics": ["Hypertext", "Codex", "Classification"],
        "github_url": "https://github.com/photon-platform/engelbart",
        "project_description": (
            "Semantic digital archive and Purple Number Augmenting Human Intellect "
            "(AUGMENT,3906,) Book Codex honoring Douglas C. Engelbart."
        ),
    },
    "nelson": {
        "kinds": ["Archives"],
        "topics": ["Hypertext", "Codex"],
        "github_url": "https://github.com/photon-platform/nelson",
        "project_description": (
            "Semantic archive and hypergraph lab dedicated to Theodor Holm Nelson — "
            "xanalogical primitives, transclusion, zzstructure, and parallel reading tracks."
        ),
    },
    "orders": {
        "kinds": ["Orders", "Archives"],
        "topics": ["Classification", "Orders", "Hypertext"],
        "github_url": "https://github.com/photon-platform/orders",
        "project_description": (
            "Classic information & library orders — Library of Congress Classification "
            "(linked to Mount Angel Abbey Library), Dewey 1876, UDC, Ranganathan PMEST, "
            "and W3C SKOS export under Orders Protocol v1.0."
        ),
    },
}

if "autoapi.extension" in extensions:
    extensions.remove("autoapi.extension")

# Keep only local inventories present on disk for warning-free offline builds
for _key in list(intersphinx_mapping.keys()):
    _entry = intersphinx_mapping[_key]
    _target = _entry[1] if isinstance(_entry, tuple) and len(_entry) >= 2 else None
    _local = _target[0] if isinstance(_target, tuple) and _target else _target
    if not (isinstance(_local, str) and Path(_local).is_file()):
        intersphinx_mapping.pop(_key, None)

html_theme = "foundation"
site_title = "PHOTON platform"
project = site_title
html_title = site_title
blog_title = site_title
html_favicon = "_static/logo.png"

html_baseurl = "https://photon-platform.github.io/"
html_base_url = "https://photon-platform.github.io/"
blog_baseurl = "https://photon-platform.github.io/"
