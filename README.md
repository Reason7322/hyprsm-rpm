# hyprsm-rpm

Shared Forge/Qwen/KatCoder/ChatGPT engineering project.

## Workspace ownership

- Forge: /home/reason/Projects/ForgeProjects/hyprsm-rpm
- Qwen: /home/reason/Projects/QwenProjects/hyprsm-rpm
- KatCoder: /home/reason/Projects/KatCoderProjects/hyprsm-rpm
- ChatGPT: /home/reason/Projects/ChatGPTProjects/hyprsm-rpm
- Neutral exchange: /home/reason/Projects/AgentHandoff/hyprsm-rpm.git
- Durable GitHub mirror: https://github.com/Reason7322/hyprsm-rpm

Use the handoff remote for agent-to-agent transfer.
Use the github remote for durable off-machine checkpoints.
Every meaningful checkpoint must push and verify the same branch/SHA on both remotes.
Do not merge into main merely to checkpoint.
Do not copy working directories between agents.

## RPM packaging (qwen/rpm-packaging)

`hyprsm.spec` packages hyprsm 0.1.0 from upstream commit
`6e13e7e1e1481e2ec6657d4ae67435387e1ac635` (upstream has no tags; the
source tarball is vendored under `sources/`).

Build requirements on Fedora 45: `rpm-build`, `hyprtoolkit-devel`,
`hyprutils-devel`, `cmake`, `gcc-c++`, `pkgconf-pkg-config`,
`libdrm-devel`, `pixman-devel`, `libxkbcommon-devel`.

```sh
./build.sh   # output lands in build-rpm/RPMS/
```

The built RPM is published as a GitHub release asset, not committed here.
