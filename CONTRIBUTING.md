# Development

With Lua 5.1 and Python 3 installed:

```sh
luac5.1 -p 500miles.lua tests/test.lua
lua5.1 tests/test.lua
python3 tests/check-wow-targets.py
python3 tests/package.py
```

The last command builds `dist/500miles-1.2.1.zip`, reads every member back, checks TOC targets, preserves exact music bytes, and writes SHA256. ZIP contains a single `500miles` directory ready for `Interface/AddOns`, including README and compatibility notes.

GitHub Actions runs on PRs, master pushes and weekly. It checks current Blizzard client patches/API references, Lua behavior and installable ZIP. A new WoW patch fails compatibility check until reviewed; CI never publishes a new compatibility claim automatically. A release is built and published only when a tag matching the version in `500miles.toc` is pushed, for example `v1.2.0`. Renovate updates actual pinned GitHub Actions dependencies: all dependency updates including major/minor/patch, pins/digests, submodules and security updates can merge only after branch-required checks. A metadata-only workflow queues Dependabot automatic merges; product PRs are excluded. Lua is supplied by Ubuntu's maintained package repository for 5.1 syntax testing. No runtime libraries are bundled with this addon.

GitHub vulnerability alerts/security fixes, secret scanning/push protection and private reporting are repository settings. CodeQL scans Python maintenance tools and GitHub Actions workflows. Lua itself is unsupported by CodeQL; no supported application package manifest exists for dependency submission. Dependency review covers supported manifests such as Actions. Music rights remain **Copyright Widrir, all rights reserved**. Packaging changes do not grant additional music permissions.

## Behavior

This update uses the current `C_CVar` API, handles explicit Start/Stop Auto Run and Move And Steer bindings, keeps helper functions local, and only stops its own valid sound handle. Failed playback leaves game music untouched. If the addon temporarily disabled game music, it restores the original setting on stop/logout; music that you had already disabled stays disabled. Existing Widrir recordings are unchanged.

Lua behavior and package contents are checked automatically. In-game testing is still required; this package does not claim verified playback in each game client. Future/PTR/beta and historical private-server clients are outside the current live-target list.
