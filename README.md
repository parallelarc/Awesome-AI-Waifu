# Awesome AI Waifu

<p align="center">
  <a href="https://awesome.re"><img src="https://img.shields.io/badge/Awesome-list-blue?style=for-the-badge" alt="Awesome"></a>
  <a href="http://creativecommons.org/publicdomain/zero/1.0/"><img src="https://img.shields.io/badge/License-CC0%201.0-lightgrey?style=for-the-badge" alt="License: CC0-1.0"></a>
  <a href="README.zh-CN.md"><img src="https://img.shields.io/badge/README-中文-red?style=for-the-badge" alt="中文"></a>
  <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-welcome-brightgreen?style=for-the-badge" alt="PRs Welcome"></a>
</p>

A curated list of actively maintained open-source projects and open-weight models for building an **AI Waifu** — defined here as an **embodied, persona-driven Personal Agent** that you own and self-host.

> 📅 **Last Updated**: 2026-12-16 · ⚠️ GitHub star counts are auto-synced via GitHub Actions. Unmaintained projects are pruned regularly.

## Contents

- [AI Waifu as a Personal Agent](#ai-waifu-as-a-personal-agent)
- [Personal Agent Runtimes](#personal-agent-runtimes)
- [Embodied Companion Agents](#embodied-companion-agents)
- [Memory & Identity](#memory--identity)
- [Realtime Voice & Multimodal](#realtime-voice--multimodal)
- [Open-Weight Models](#open-weight-models)
- [Avatar & Embodiment](#avatar--embodiment)
- [Community & Curated Lists](#community--curated-lists)
- [Contributing](#contributing)
- [License](#license)

---

## AI Waifu as a Personal Agent

An AI Waifu is not a shallow chat wrapper or a commercial dating app. It is a **Personal Agent with continuous identity, long-term memory, multimodal embodiment, and real-world agency** — running on open-source software and open-weight models you control.

```text
┌──────────────────────────────────────────────────────────┐
│  Avatar & Multimodal Embodiment  (Live2D / VRM / Voice)  │
├──────────────────────────────────────────────────────────┤
│  Memory & Identity               (Persona / Episodic KG) │
├──────────────────────────────────────────────────────────┤
│  Personal Agent Runtime          (Tools / Skills / IM)   │
├──────────────────────────────────────────────────────────┤
│  Open-Weight Models              (LLM / Omni / ASR / TTS)│
├──────────────────────────────────────────────────────────┤
│  Local Sovereignty               (Open Source / Own Data)│
└──────────────────────────────────────────────────────────┘
```

| Pillar | Role in a Personal Agent |
| --- | --- |
| **Agency** | Execute real tasks through tools, MCP/skills, OS automation, games, and messaging apps with user permission. |
| **Memory & Identity** | Maintain a consistent persona and accumulate user preferences, facts, and shared experiences across sessions. |
| **Multimodal Embodiment** | Combine real-time voice (STT/TTS/S2S) and screen/camera vision with expressive Live2D, VRM, or video avatars. |
| **Open Weights & Sovereignty** | Favor open-source components and open-weight models you can host locally so you control data, memory, and permissions. |

This list covers full-stack companion agents, composable infrastructure layers, and open-weight models.

---

## Personal Agent Runtimes

The agentic backbone: local-first orchestration, cross-channel messaging, skill loops, and tool execution.

> 💡 **Note on the `*claw` ecosystem**: This list intentionally keeps only **OpenClaw**. A large wave of lightweight or sandboxed clones and imitators appeared after OpenClaw; if you want a minimal or alternative `*claw` runtime, search GitHub directly.

- [OpenClaw](https://github.com/openclaw/openclaw) ⭐ ~396k - Local-first personal AI assistant connecting 50+ messaging platforms, voice, canvas, and a rich skill ecosystem.
- [Hermes Agent](https://github.com/NousResearch/hermes-agent) ⭐ ~273k - Self-improving personal agent by Nous Research with a built-in learning loop, cross-platform messaging, and reusable skill creation.
- [LangChain](https://github.com/langchain-ai/langchain) ⭐ ~151k - General agent engineering framework for composing LLM reasoning, retrieval, memory, and tool calls.
- [Pi](https://github.com/earendil-works/pi) ⭐ ~127k - Minimal, extensible open-source agent harness (unified LLM API, durable loop, MCP, RPC, and TypeScript SDK) underlying ecosystems like OpenClaw.
- [AstrBot](https://github.com/AstrBotDevs/AstrBot) ⭐ ~48.5k - Multi-platform IM personal agent assistant and plugin framework supporting diverse LLMs and agent extensions.

---

## Embodied Companion Agents

Full-stack applications combining persona, voice, avatar embodiment, memory, and interactive agency.

- [AIRI](https://github.com/moeru-ai/airi) ⭐ ~52.4k - Self-hosted, user-owned digital companion with real-time voice, VRM/Live2D avatars, and autonomous gameplay (Minecraft, Factorio).
- [SillyTavern](https://github.com/SillyTavern/SillyTavern) ⭐ ~36.8k - Power-user character frontend supporting character cards, lorebooks, extensions, and local or cloud model backends.
- [Open-LLM-VTuber](https://github.com/Open-LLM-VTuber/Open-LLM-VTuber) ⭐ ~15.3k - Offline-capable Live2D companion with hands-free voice interruption, screen/camera vision, MCP tools, and Letta memory integration.
- [Fay](https://github.com/xszyou/Fay) ⭐ ~13.7k - Digital human agent framework connecting 2.5D/3D avatars across web, desktop, and mobile to LLMs and external workflows.
- [MaiBot](https://github.com/Mai-with-u/MaiBot) ⭐ ~7.2k - Open-source digital lifeform agent focused on warm, human-like interaction and persistent companionship across chat communities.
- [OpenHanako](https://github.com/liliMozi/openhanako) ⭐ ~6.9k - Open-source personal AI agent built around long-term memory, consistent personality, and autonomous action.
- [OpenAvatarChat](https://github.com/HumanAIGC-Engineering/OpenAvatarChat) ⭐ ~3.9k - Modular self-hosted real-time digital human chat framework decoupling ASR, LLM, TTS, and WebRTC avatar rendering.
- [Project N.E.K.O.](https://github.com/Project-N-E-K-O/N.E.K.O) ⭐ ~3.4k - Open-source companion agent platform featuring real-time voice and vision, long-term memory, Live2D/3D avatars, and a plugin market.
- [Super Agent Party](https://github.com/heshengtao/super-agent-party) ⭐ ~2.9k - All-in-one self-hosted companion combining Neuro-sama-style VRM presence with OpenClaw-style MCP tools and automation.
- [Companion](https://github.com/The-Vibe-Company/companion) ⭐ ~2.4k - Persistent AI companions powered by Pi, featuring durable execution and reproducible local development.
- [CyberVerse](https://github.com/Lynpoint/CyberVerse) ⭐ ~2.2k - Self-hosted real-time digital human agent platform with WebRTC voice-first chat, persona memory, tools, RAG, and video avatars.
- [Soul of Waifu](https://github.com/jofizcd/Soul-of-Waifu) ⭐ ~1.5k - Desktop companion app with voice chat, 2.5D/VRM/Live2D avatars, character cards v2, group rooms, and built-in local GGUF inference.
- [AITuberKit](https://github.com/tegnike/aituber-kit) ⭐ ~1.2k - Web-based AI character kit supporting VRM and Live2D avatars, multimodal interaction, streaming hooks, and multiple TTS engines.
- [z-waif](https://github.com/SugarcaneDefender/z-waif) ⭐ ~618 - Fully local AI waifu system focused on personal companionship with VTuber models and voice interaction.
- [AIwaifu](https://github.com/HRNPH/AIwaifu) ⭐ ~518 - Customizable, fine-tunable open-source AI waifu framework inspired by Neuro-sama.

---

## Memory & Identity

Persistent context, episodic recall, temporal knowledge graphs, and self-editing agent state.

- [Mem0](https://github.com/mem0ai/mem0) ⭐ ~70.6k - Drop-in memory layer for AI agents that extracts, updates, and retrieves user preferences across sessions.
- [OpenViking](https://github.com/volcengine/OpenViking) ⭐ ~43.7k - Self-evolving agent context database using a virtual filesystem abstraction to unify memory, knowledge RAG, and skills.
- [Cognee](https://github.com/topoteretes/cognee) ⭐ ~34k - Open-source agent memory SDK transforming documents and conversations into searchable knowledge graphs.
- [Graphiti](https://github.com/getzep/graphiti) ⭐ ~33.6k - Real-time temporal knowledge graph engine tracking how facts, entities, and relationships evolve over time.
- [Supermemory](https://github.com/supermemoryai/supermemory) ⭐ ~32.2k - Fast, locally runnable multimodal memory and context engine with MCP integration for personal agents.
- [Letta](https://github.com/letta-ai/letta) ⭐ ~25.7k - Stateful agent platform (formerly MemGPT) enabling agents to manage and self-edit long-term memory blocks.
- [MemOS](https://github.com/MemTensor/MemOS) ⭐ ~12.7k - Self-evolving memory operating system for LLMs and agents supporting persistent recall, hybrid retrieval, and cross-task skill reuse.
- [Honcho](https://github.com/plastic-labs/honcho) ⭐ ~8.5k - Stateful memory library that models user personas, preferences, and evolving peer relationships for companion and personal agents.

---

## Realtime Voice & Multimodal

Low-latency voice agent pipelines, full-duplex audio models, and expressive open-source speech synthesis.

- [Fish Speech](https://github.com/fishaudio/fish-speech) ⭐ ~34.2k - High-quality multilingual open-source TTS with zero-shot and few-shot voice cloning.
- [Chatterbox](https://github.com/resemble-ai/chatterbox) ⭐ ~28.8k - Open-source TTS model by Resemble AI supporting expressive emotion control and natural voice synthesis.
- [IndexTTS](https://github.com/index-tts/index-tts) ⭐ ~25.6k - Industrial-grade zero-shot controllable TTS with fine-grained emotion control and short-clip voice cloning.
- [CosyVoice](https://github.com/QwenAudio/CosyVoice) ⭐ ~24.8k - Multilingual streaming speech generation stack supporting zero-shot cloning and instruction-controlled prosody.
- [Pipecat](https://github.com/pipecat-ai/pipecat) ⭐ ~17.8k - Open-source Python framework for building real-time voice and multimodal conversational agent pipelines.
- [LiveKit Agents](https://github.com/livekit/agents) ⭐ ~15.6k - Framework for running low-latency voice and video AI agents inside real-time communication rooms.
- [Moshi](https://github.com/kyutai-labs/moshi) ⭐ ~11.7k - Open-source end-to-end full-duplex spoken dialogue foundation model powered by the Mimi streaming neural audio codec.
- [TEN Framework](https://github.com/TEN-framework/ten-framework) ⭐ ~11.3k - Low-latency real-time conversational voice and multimodal agent framework with turn detection and avatar extensions.

---

## Open-Weight Models

Open-weight foundation, omni-modal, and speech recognition models suited for local-first and self-hosted personal agents.

- [Qwen4 (`Qwen4-35B-A3B`)](https://huggingface.co/Qwen/Qwen4-35B-A3B) - Apache-2.0 multimodal MoE (35B total / 3B active, 1M context, native text/image/video) with day-0 Ollama, llama.cpp, and vLLM support.
- [Qwen3-Omni (`Qwen3-Omni-30B-A3B-Instruct`)](https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct) - Native omni-modal MoE processing text, audio, images, and video with real-time streaming speech output.
- [Cohere Command A+](https://huggingface.co/CohereLabs/command-a-plus-05-2026-bf16) - Apache-2.0 sparse MoE (218B total / 25B active) with native vision, multilingual reasoning, and strong agentic tool use.
- [Cohere Transcribe 2.0](https://huggingface.co/CohereLabs/cohere-transcribe-2.0) - Open-weight 2B multilingual ASR model (plus a 450M Nano variant) with word-level timestamps for local voice agents.
- [DeepSeek-V4.1-Flash](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) - Long-horizon multimodal MoE (1M context) engineered for visual understanding and computer-use agent workflows.
- [Gemma 4](https://huggingface.co/google/gemma-4-26B-A4B-it) - Apache-2.0 open-weight multimodal family (dense and 26B-A4B MoE variants) with thinking mode and tool-use capabilities.
- [GLM-5.3-Flash](https://huggingface.co/zai-org/GLM-5.3-Flash) - Native multimodal MoE (320B total / 18B active) with tunable reasoning budgets and agentic tool execution.
- [MiniCPM-V / MiniCPM-o](https://github.com/OpenBMB/MiniCPM-V) ⭐ ~27.3k - Edge-optimized open-weight multimodal family designed to see, hear, and interact directly on local devices.

---

## Avatar & Embodiment

Live2D/VRM rendering, real-time video digital humans, lip sync, facial expressions, and avatar-to-LLM bridges.

- [LiveTalking](https://github.com/lipku/LiveTalking) ⭐ ~12k - Real-time interactive streaming digital human engine with low-latency audio-driven video output.
- [MuseTalk](https://github.com/TMElyralab/MuseTalk) ⭐ ~7.3k - Real-time high-FPS audio-driven lip synchronization model widely integrated into open digital human pipelines.
- [three-vrm](https://github.com/pixiv/three-vrm) ⭐ ~2.4k - Library for loading, animating, and controlling VRM 3D avatars in Three.js web apps.
- [ChatdollKit](https://github.com/uezo/ChatdollKit) ⭐ ~1.3k - Unity SDK for turning 3D models into conversational agents with synchronized voice, facial expressions, and motion.
- [AIAvatarKit](https://github.com/uezo/aiavatarkit) ⭐ ~713 - Fast conversational avatar framework bridging STT, LLM dialogue, TTS, and multimodal avatar control.

---

## Community & Curated Lists

- [awesome-ai-companion](https://github.com/DasterProkio/awesome-ai-companion) ⭐ ~1.4k - Active curated directory of open-source AI companions, desktop pets, long-term memory tools, and proactive chat projects.
- [Awesome AI VTubers](https://github.com/proj-airi/awesome-ai-vtubers) ⭐ ~542 - Curated list of AI VTuber projects, voice models, toolchains, and community resources.
- [awesome-agentic-ai-waifus](https://github.com/yuri-os/awesome-agentic-ai-waifus) ⭐ ~10 - Open-source-first directory focused on agentic AI companion frameworks and tooling.

---

## Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.

## License

This list is released under [CC0-1.0](LICENSE).
