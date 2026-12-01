---
name: cargo-gc
description: Set up cargo-gc, run Rust builds and tests through it, or reclaim space in a Cargo build directory.
---

Run `cargo gc --version` to check the installation. If missing and Rust is at least 1.89, install with `cargo install --git https://github.com/leostera/cargo-gc --locked`. Verify the version again.

Use `cargo gc build`, `cargo gc test`, and `cargo gc clippy` from the workspace. Keep the project's usual Cargo arguments. Put toolchain overrides immediately after `gc`, as in `cargo gc +nightly build`.

To reclaim space from older builds, first run the project's usual Cargo commands through cargo-gc. Then run `cargo gc --unused --dry-run`, report what it would remove, and get approval before running `cargo gc --unused`. Collection applies to the build directory Cargo resolves for that workspace.

See the [upstream setup guide](https://cargo-gc.leostera.dev/llms.txt) for other installation methods and configuration.
