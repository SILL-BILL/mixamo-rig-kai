from functools import lru_cache
from pathlib import Path
import tomllib

import bpy


@lru_cache(maxsize=1)
def get_addon_version_label():
    """Use installed Extension metadata, even when Blender removes bl_info."""
    manifest_path = Path(__file__).resolve().parents[1] / "blender_manifest.toml"
    with manifest_path.open("rb") as manifest_file:
        manifest = tomllib.load(manifest_file)
    return f"{manifest['name']} v{manifest['version']}"


def get_addon_preferences():
    return bpy.context.preferences.addons[__package__].preferences
