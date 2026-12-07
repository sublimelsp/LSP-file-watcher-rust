from __future__ import annotations

from LSP.plugin import ST_STORAGE_PATH
from lsp_utils import download_and_extract_github_asset
from lsp_utils import fetch_latest_github_release_tag
from lsp_utils import InstallDirectory
from lsp_utils import PlatformAssets
from lsp_utils import select_platform_asset
from pathlib import Path
import json
import sublime

__all__ = [
    'resolve_watcher_binary',
]

PACKAGE_NAME = __name__.split('.')[0]
GITHUB_REPO = 'sublimelsp/LSP-file-watcher-rust'
BINARY_NAME = 'rust-watcher.exe' if sublime.platform() == 'windows' else 'rust-watcher'
# Gzipped binaries attached to the GitHub release of every version of the package.
ASSETS: PlatformAssets = {
    'linux-arm64': 'rust-watcher-linux-arm64.gz',
    'linux-x64': 'rust-watcher-linux-x64.gz',
    'osx-arm64': 'rust-watcher-osx-arm64.gz',
    'osx-x64': 'rust-watcher-osx-x64.gz',
    'windows-arm64': 'rust-watcher-windows-arm64.exe.gz',
    'windows-x64': 'rust-watcher-windows-x64.exe.gz',
}
# Built with `cargo build --release`, when the package runs from a clone of the repository.
LOCAL_BUILD_PATH = Path(__file__).parent.parent / 'target' / 'release' / BINARY_NAME


def resolve_watcher_binary() -> Path:
    """
    Return the path to the watcher binary, downloading it first if it's not installed yet.

    Blocks while downloading so don't call it on the main thread.
    """
    if LOCAL_BUILD_PATH.is_file():
        return LOCAL_BUILD_PATH
    # The binary of the release matching the installed version of the package, or the latest one when the package
    # wasn't installed by Package Control.
    tag = _get_package_version() or fetch_latest_github_release_tag(GITHUB_REPO)
    asset = select_platform_asset(ASSETS)
    install_dir = InstallDirectory(Path(ST_STORAGE_PATH, PACKAGE_NAME), 'rust-watcher', tag, asset)
    binary_dir = install_dir.install(lambda path: download_and_extract_github_asset(
        GITHUB_REPO, tag, asset, path, executables=[BINARY_NAME], filename=f'{BINARY_NAME}.gz'))
    return binary_dir / BINARY_NAME


def _get_package_version() -> str | None:
    """Return the installed version of the package, or `None` when it wasn't installed by Package Control."""
    try:
        return json.loads(sublime.load_resource(f'Packages/{PACKAGE_NAME}/package-metadata.json'))['version']
    except Exception:
        return None
