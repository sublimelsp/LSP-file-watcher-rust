# LSP-file-watcher-rust

A non-native file watcher implementation for [LSP](https://packagecontrol.io/packages/LSP) that enables support for the `workspace/didChangeWatchedFiles` LSP notification. Implemented in Rust using [notify](https://github.com/notify-rs/notify). It has smaller footprint compared to [LSP-file-watcher-chokidar](https://github.com/sublimelsp/LSP-file-watcher-chokidar) and does not require a Node.js runtime.

## Installation

* Install `LSP-file-watcher-rust` from Package Control
* Restart Sublime.

The watcher binary for your platform is downloaded from the [GitHub release](https://github.com/sublimelsp/LSP-file-watcher-rust/releases) matching the installed version of the package, into the `Package Storage/LSP-file-watcher-rust` directory, the first time a file watcher is needed.

## Development

When the package runs from a clone of this repository, a binary built with `cargo build --release` (in `target/release/`) is used if it exists. Otherwise the binary of the latest release is downloaded.
