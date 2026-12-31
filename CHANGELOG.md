
---

### `CHANGELOG.md`

```markdown
# Changelog

All notable changes to CShia are documented here.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [0.1.0] — 2025-01-01

### Added
- Initial release.
- Platform detection (`android-local`, `android-adb`, `unsupported`).
- Lexer, parser, and interpreter for the CShia DSL.
- Built-ins: `echo`, `color`, `help`, `finish`/`close`/`exit`/`quit`.
- `cd` commands: create/delete/list/copy/move for files and folders.
- `sys` commands: `info`, `storage`.
- Interactive REPL via `Shia().run()`.
- CLI entry point `cshia`.
