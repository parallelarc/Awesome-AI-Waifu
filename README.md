# Awesome AI Waifu

<p align="center">
  <a href="https://awesome.re"><img src="https://img.shields.io/badge/Awesome-list-blue?style=for-the-badge" alt="Awesome"></a>
  <a href="http://creativecommons.org/publicdomain/zero/1.0/"><img src="https://img.shields.io/badge/License-CC0%201.0-lightgrey?style=for-the-badge" alt="License: CC0-1.0"></a>
  <a href="README.zh-CN.md"><img src="https://img.shields.io/badge/README-中文-red?style=for-the-badge" alt="中文"></a>
  <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-welcome-brightgreen?style=for-the-badge" alt="PRs Welcome"></a>
</p>

A curated list of open-source projects for building an **AI Waifu** — defined here as an **embodied, persona-driven Personal Agent** that you own and self-host.

> 📅 **Last Updated**: 2026-12-16 · ⚠️ Star counts are auto-synced from GitHub.

## Contents

- [AI Waifu as a Personal Agent](#ai-waifu-as-a-personal-agent)
- [Personal Agent Runtimes](#personal-agent-runtimes)
- [Embodied Companion Agents](#embodied-companion-agents)
- [Memory & Identity](#memory--identity)
- [Realtime Voice & Multimodal](#realtime-voice--multimodal)
- [Avatar & Embodiment](#avatar--embodiment)
- [Community & Curated Lists](#community--curated-lists)
- [Contributing](#contributing)
- [License](#license)

---

## AI Waifu as a Personal Agent

An AI Waifu is not a shallow chat wrapper or a commercial dating app. It is a **Personal Agent with continuous identity, long-term memory, multimodal embodiment, and real-world agency** — running on infrastructure you control.

```text
┌──────────────────────────────────────────────────────────┐
│  Avatar & Multimodal Embodiment  (Live2D / VRM / Voice)  │
├──────────────────────────────────────────────────────────┤
│  Memory & Identity               (Persona / Episodic KG) │
├──────────────────────────────────────────────────────────┤
│  Personal Agent Runtime          (Tools / Skills / IM)   │
├──────────────────────────────────────────────────────────┤
│  Local Sovereignty               (Open Source / Own Data)│
└──────────────────────────────────────────────────────────┘
```

| Pillar | Role in a Personal Agent |
| --- | --- |
| **Agency** | Execute real tasks through tools, MCP/skills, OS automation, games, and messaging apps with user permission. |
| **Memory & Identity** | Maintain a consistent persona and accumulate user preferences, facts, and shared experiences across sessions. |
| **Multimodal Embodiment** | Combine real-time voice (STT/TTS/S2S) and screen/camera vision with expressive Live2D or VRM avatars. |
| **Local Sovereignty** | Prioritize open-source, self-hostable components so you own your weights, memory store, and tool permissions. |

This list covers both full-stack companion agents and composable building blocks across each layer.

---

## Personal Agent Runtimes

The agentic backbone: local-first orchestration, cross-channel messaging, skill loops, and tool execution.

- [OpenClaw](https://github.com/openclaw/openclaw) ⭐ ~396k - Local-first personal AI assistant connecting 50+ messaging platforms, voice, canvas, and a rich skill ecosystem.
- [Hermes Agent](https://github.com/NousResearch/hermes-agent) ⭐ ~273k - Self-improving personal agent by Nous Research with a built-in learning loop, cross-platform messaging, and reusable skill creation.
- [LangChain](https://github.com/langchain-ai/langchain) ⭐ ~151k - General agent engineering framework for composing LLM reasoning, retrieval, memory, and tool calls.
- [AstrBot](https://github.com/AstrBotDevs/AstrBot) ⭐ ~48.5k - Multi-platform IM personal agent assistant and plugin framework supporting diverse LLMs and agent extensions.

---

## Embodied Companion Agents

Full-stack applications combining persona, voice, avatar embodiment, memory, and interactive agency.

- [AIRI](https://github.com/moeru-ai/airi) ⭐ ~52.4k - Self-hosted, user-owned digital companion with real-time voice, VRM/Live2D avatars, and autonomous gameplay (Minecraft, Factorio).
- [SillyTavern](https://github.com/SillyTavern/SillyTavern) ⭐ ~36.8k - Power-user character frontend supporting character cards, lorebooks, extensions, and local or cloud model backends.
- [Open-LLM-VTuber](https://github.com/Open-LLM-VTuber/Open-LLM-VTuber) ⭐ ~15.3k - Offline-capable Live2D companion with hands-free voice interruption, screen/camera vision, MCP tools, and Letta memory integration.
- [Fay](https://github.com/xszyou/Fay) ⭐ ~13.7k - Digital human agent framework connecting 2.5D/3D avatars across web, desktop, and mobile to LLMs and external workflows.
- [Project N.E.K.O.](https://github.com/Project-N-E-K-O/N.E.K.O) ⭐ ~3.4k - Open-source companion agent platform featuring real-time voice and vision, long-term memory, Live2D/3D avatars, and a plugin market.
- [Super Agent Party](https://github.com/heshengtao/super-agent-party) ⭐ ~2.9k - All-in-one self-hosted companion combining Neuro-sama-style VRM presence with OpenClaw-style MCP tools and automation.
- [Soul of Waifu](https://github.com/jofizcd/Soul-of-Waifu) ⭐ ~1.5k - Desktop companion app with voice chat, 2.5D/VRM/Live2D avatars, character cards v2, group rooms, and built-in local GGUF inference.
- [AITuberKit](https://github.com/tegnike/aituber-kit) ⭐ ~1.2k - Web-based AI character kit supporting VRM and Live2D avatars, multimodal interaction, streaming hooks, and multiple TTS engines.
- [z-waif](https://github.com/SugarcaneDefender/z-waif) ⭐ ~618 - Fully local AI waifu system focused on personal companionship with VTuber models and voice interaction.
- [AIwaifu](https://github.com/HRNPH/AIwaifu) ⭐ ~518 - Customizable, fine-tunable open-source AI waifu framework inspired by Neuro-sama.
- [ai-waifu](https://github.com/JarikDem-Bot/ai-waifu) ⭐ ~158 - Voice-interactive AI waifu pairing a VTuber avatar with voice assistant features.
- [WaifuOS](https://github.com/uezo/WaifuOS) ⭐ ~36 - All-in-one waifu character and world software suite integrating dialogue, voice synthesis, and persistence.

---

## Memory & Identity

Persistent context, episodic recall, temporal knowledge graphs, and self-editing agent state.

- [Mem0](https://github.com/mem0ai/mem0) ⭐ ~70.6k - Drop-in memory layer for AI agents that extracts, updates, and retrieves user preferences across sessions.
- [Cognee](https://github.com/topoteretes/cognee) ⭐ ~34k - Open-source agent memory SDK transforming documents and conversations into searchable knowledge graphs.
- [Graphiti](https://github.com/getzep/graphiti) ⭐ ~33.6k - Real-time temporal knowledge graph engine tracking how facts, entities, and relationships evolve over time.
- [Letta](https://github.com/letta-ai/letta) ⭐ ~25.7k - Stateful agent platform (formerly MemGPT) enabling agents to manage and self-edit long-term memory blocks.

---

## Realtime Voice & Multimodal

Low-latency voice agent pipelines and open-source speech synthesis for expressive character voices.

- [Fish Speech](https://github.com/fishaudio/fish-speech) ⭐ ~34.2k - High-quality multilingual open-source TTS with zero-shot and few-shot voice cloning.
- [Chatterbox](https://github.com/resemble-ai/chatterbox) ⭐ ~28.8k - Open-source TTS model by Resemble AI supporting expressive emotion control and natural voice synthesis.
- [CosyVoice](https://github.com/QwenAudio/CosyVoice) ⭐ ~24.8k - Multilingual streaming speech generation stack supporting zero-shot cloning and instruction-controlled prosody.
- [Pipecat](https://github.com/pipecat-ai/pipecat) ⭐ ~17.8k - Open-source Python framework for building real-time voice and multimodal conversational agent pipelines.
- [LiveKit Agents](https://github.com/livekit/agents) ⭐ ~15.6k - Framework for running low-latency voice and video AI agents inside real-time communication rooms.
- [Kokoro](https://github.com/hexgrad/kokoro) ⭐ ~10.8k - Compact, fast 82M-parameter open-weight TTS model ideal for local low-latency speech generation.

---

## Avatar & Embodiment

Live2D/VRM rendering, facial expressions, gestures, and avatar-to-LLM bridges.

- [three-vrm](https://github.com/pixiv/three-vrm) ⭐ ~2.4k - Library for loading, animating, and controlling VRM 3D avatars in Three.js web apps.
- [ChatdollKit](https://github.com/uezo/ChatdollKit) ⭐ ~1.3k - Unity SDK for turning 3D models into conversational agents with synchronized voice, facial expressions, and motion.
- [AIAvatarKit](https://github.com/uezo/aiavatarkit) ⭐ ~713 - Fast conversational avatar framework bridging STT, LLM dialogue, TTS, and multimodal avatar control.

---

## Community & Curated Lists

- [Awesome AI VTubers](https://github.com/proj-airi/awesome-ai-vtubers) ⭐ ~542 - Curated list of AI VTuber projects, voice models, toolchains, and community resources.
- [awesome-agentic-ai-waifus](https://github.com/yuri-os/awesome-agentic-ai-waifus) ⭐ ~10 - Open-source-first directory focused on agentic AI companion frameworks and tooling.
- [awesome-waifutech](https://github.com/corollari/awesome-waifutech) ⭐ ~5 - Historical collection of early waifu-centered tech projects (outdated).

---

## Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.

## License

This list is released under [CC0-1.0](LICENSE).
