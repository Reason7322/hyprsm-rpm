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
