# Awesome AI Waifu

<p align="center">
  <a href="https://awesome.re"><img src="https://img.shields.io/badge/Awesome-list-blue?style=for-the-badge" alt="Awesome"></a>
  <a href="http://creativecommons.org/publicdomain/zero/1.0/"><img src="https://img.shields.io/badge/License-CC0%201.0-lightgrey?style=for-the-badge" alt="License: CC0-1.0"></a>
  <a href="README.md"><img src="https://img.shields.io/badge/README-English-blue?style=for-the-badge" alt="English"></a>
  <a href="CONTRIBUTING.zh-CN.md"><img src="https://img.shields.io/badge/PRs-welcome-brightgreen?style=for-the-badge" alt="PRs Welcome"></a>
</p>

收录持续维护的开源项目与开源权重模型，用于构建 **AI Waifu**——在这里，我们将 AI Waifu 定义为 **Personal Agent 的一种形态**：由用户本地自主掌控、具备人格连续性与多模态具身交互能力的个人智能体（Embodied, Persona-Driven Personal Agent）。

> 📅 **最后更新时间**: 2026-12-16 · ⚠️ GitHub Star 数通过 GitHub Actions 自动同步，长期停更项目会定期清理。

## 目录

- [作为 Personal Agent 的 AI Waifu](#作为-personal-agent-的-ai-waifu)
- [智能体底座与行动层](#智能体底座与行动层)
- [全栈伴侣型 Personal Agent](#全栈伴侣型-personal-agent)
- [长期记忆与状态层](#长期记忆与状态层)
- [实时语音与多模态管道](#实时语音与多模态管道)
- [开源模型](#开源模型)
- [虚拟形象与动作驱动](#虚拟形象与动作驱动)
- [社区与精选列表](#社区与精选列表)
- [如何贡献](#如何贡献)
- [许可协议](#许可协议)

---

## 作为 Personal Agent 的 AI Waifu

AI Waifu 不是简单的聊天套壳或商业恋爱 App，而是**叠加了持续人格、长期记忆、多模态具身形象与真实行动能力的 Personal Agent**，运行在用户自己掌控的开源软件与开源模型之上。

```text
┌──────────────────────────────────────────────────────────┐
│  虚拟形象与多模态具身    (Live2D / VRM / 语音 / 视觉)      │
├──────────────────────────────────────────────────────────┤
│  长期记忆与身份连续性    (人设 / 情景记忆 / 知识图谱)      │
├──────────────────────────────────────────────────────────┤
│  Personal Agent 底座     (工具调用 / Skills / IM 渠道)     │
├──────────────────────────────────────────────────────────┤
│  开源模型底座            (LLM / 全模态 / ASR / TTS)       │
├──────────────────────────────────────────────────────────┤
│  本地优先与用户主权      (开源自托管 / 数据与权限归己)      │
└──────────────────────────────────────────────────────────┘
```

| 支柱 | 在 Personal Agent 中的作用 |
| --- | --- |
| **行动能力（Agency）** | 经用户授权调用工具、MCP/技能，参与操作系统自动化、游戏协作与即时通讯任务。 |
| **记忆与身份（Memory & Identity）** | 在跨会话中维持稳定人设，持续沉淀用户偏好、事实档案与共同经历。 |
| **多模态具身（Embodiment）** | 融合实时语音（STT/TTS/S2S）、屏幕/摄像头视觉感知与 Live2D/VRM/视频数字人表情动作。 |
| **开源权重与主权（Sovereignty）** | 优先采用开源组件与开源权重模型，由用户完全掌控模型、记忆存储与工具权限。 |

本列表同时覆盖全栈伴侣型智能体应用、各层可组合的开源基础设施以及开源权重模型。

---

## 智能体底座与行动层

Personal Agent 的“大脑与手脚”：本地优先编排、多平台消息接入、技能自演化与工具执行。

> 💡 **关于 `*claw` 生态说明**：本列表仅保留 **OpenClaw**。在 OpenClaw 之后涌现了大量轻量化、容器隔离等不同方向的模仿者与衍生实现，为避免清单冗余不再逐一收录，读者可直接在 GitHub 自行搜索相关替代项目。

- [OpenClaw](https://github.com/openclaw/openclaw) ⭐ ~396k - 本地优先的个人 AI 助手底座，支持 50+ 即时通讯平台、语音交互、实时画布与丰富的技能生态。
- [Hermes Agent](https://github.com/NousResearch/hermes-agent) ⭐ ~273k - Nous Research 开源的自演化个人智能体，内置学习闭环、跨平台消息接入与可复用技能沉淀。
- [LangChain](https://github.com/langchain-ai/langchain) ⭐ ~151k - 通用智能体工程框架，用于组合大模型推理、检索记忆与工具调用工作流。
- [Pi](https://github.com/earendil-works/pi) ⭐ ~127k - 极简、高度可扩展的开源 Agent Harness 工具包（统一 LLM API、持久化循环、MCP、RPC 与 TypeScript SDK），也是 OpenClaw 等生态的底层基座。
- [AstrBot](https://github.com/AstrBotDevs/AstrBot) ⭐ ~48.5k - 支持多即时通讯平台、多模型后端与丰富插件体系的开源个人 Agent 助手框架。

---

## 全栈伴侣型 Personal Agent

将人格设定、实时语音、虚拟形象、长期记忆与行动能力融为一体的开源伴侣型应用。

- [AIRI](https://github.com/moeru-ai/airi) ⭐ ~52.4k - 自托管、用户自主掌控的数字生命伴侣，支持实时语音、VRM/Live2D 形象以及 Minecraft/Factorio 等游戏互动。
- [SillyTavern](https://github.com/SillyTavern/SillyTavern) ⭐ ~36.8k - 面向进阶用户的角色对话前端，完整支持角色卡、世界书、插件扩展及各类本地/云端模型后端。
- [Open-LLM-VTuber](https://github.com/Open-LLM-VTuber/Open-LLM-VTuber) ⭐ ~15.3k - 可完全离线运行的跨平台 Live2D 伴侣，支持免提语音打断、屏幕/摄像头视觉感知、MCP 工具与 Letta 记忆。
- [Fay](https://github.com/xszyou/Fay) ⭐ ~13.7k - 开源数字人 Agent 框架，可将 2.5D/3D、桌面与移动端数字人连接至大模型及外部业务流程。
- [MaiBot](https://github.com/Mai-with-u/MaiBot) ⭐ ~7.2k - 专注类人交互、温暖感与长期陪伴的开源数字生命 Agent，在聊天社区生态中非常活跃。
- [OpenHanako](https://github.com/liliMozi/openhanako) ⭐ ~6.9k - 围绕长期记忆、稳定人格与自主行动能力构建的开源 Personal AI Agent。
- [OpenAvatarChat](https://github.com/HumanAIGC-Engineering/OpenAvatarChat) ⭐ ~3.9k - 高度模块化的自托管实时数字人对话框架，解耦 ASR、LLM、TTS 与 WebRTC 形象渲染层。
- [Project N.E.K.O.](https://github.com/Project-N-E-K-O/N.E.K.O) ⭐ ~3.4k - 开源伙伴 Agent 平台，集实时语音视觉、长期记忆、Live2D/3D 形象、游戏陪伴与插件市场于一体。
- [Super Agent Party](https://github.com/heshengtao/super-agent-party) ⭐ ~2.9k - 自托管全能 AI 伴侣，将 Neuro-sama 风格的 VRM 形象与 OpenClaw 风格的 MCP 工具及自动化结合。
- [Companion](https://github.com/The-Vibe-Company/companion) ⭐ ~2.4k - 基于 Pi 构建的持久化 AI 伴侣项目，支持持久执行与可复现本地开发。
- [CyberVerse](https://github.com/Lynpoint/CyberVerse) ⭐ ~2.2k - 自托管实时数字人 Agent 平台，整合 WebRTC 语音优先交互、人格记忆、工具调用、RAG 与视频形象。
- [Soul of Waifu](https://github.com/jofizcd/Soul-of-Waifu) ⭐ ~1.5k - 桌面端 AI 伴侣应用，支持语音通话、2.5D/VRM/Live2D 形象、角色卡 v2、群聊房间与内置本地 GGUF 推理。
- [AITuberKit](https://github.com/tegnike/aituber-kit) ⭐ ~1.2k - 浏览器端 AI 角色交互套件，支持 VRM/Live2D 形象、多模态输入、直播接入与多款语音合成引擎。
- [z-waif](https://github.com/SugarcaneDefender/z-waif) ⭐ ~618 - 主打全本地自托管的 AI Waifu 系统，集成虚拟主播形象与语音陪伴交互。
- [AIwaifu](https://github.com/HRNPH/AIwaifu) ⭐ ~518 - 受 Neuro-sama 启发的可微调、可定制开源 AI Waifu 框架。

---

## 长期记忆与状态层

跨会话上下文、情景回忆、时序知识图谱与智能体自编辑状态管理。

- [Mem0](https://github.com/mem0ai/mem0) ⭐ ~70.6k - 即插即用的智能体记忆层，可从对话中持续抽取、更新并检索用户偏好与上下文。
- [OpenViking](https://github.com/volcengine/OpenViking) ⭐ ~43.7k - 自演化智能体上下文数据库，通过虚拟文件系统统一管理记忆、知识 RAG 与技能。
- [Cognee](https://github.com/topoteretes/cognee) ⭐ ~34k - 开源智能体记忆 SDK，将文档与对话沉淀为可检索的长期知识图谱。
- [Graphiti](https://github.com/getzep/graphiti) ⭐ ~33.6k - 面向智能体的实时时序知识图谱引擎，用于追踪事实、实体与关系的动态演进。
- [Supermemory](https://github.com/supermemoryai/supermemory) ⭐ ~32.2k - 高性能、可完全本地运行的多模态记忆与上下文引擎，提供面向个人智能体的 MCP 集成。
- [Letta](https://github.com/letta-ai/letta) ⭐ ~25.7k - 有状态智能体平台（原 MemGPT），支持智能体自主管理和编辑长期记忆块。
- [MemOS](https://github.com/MemTensor/MemOS) ⭐ ~12.7k - 面向 LLM 与智能体的自演化记忆操作系统，支持超长持久化回忆、混合检索与跨任务技能复用。
- [Honcho](https://github.com/plastic-labs/honcho) ⭐ ~8.5k - 强调用户画像与关系推理的有状态记忆库，适合构建具备长期陪伴理解力的个人智能体。

---

## 实时语音与多模态管道

低延迟语音智能体管线、全双工语音模型与高表现力开源语音合成模型。

- [Fish Speech](https://github.com/fishaudio/fish-speech) ⭐ ~34.2k - 高质量多语种开源 TTS，支持零样本与少样本角色音色克隆。
- [Chatterbox](https://github.com/resemble-ai/chatterbox) ⭐ ~28.8k - Resemble AI 开源的高质量 TTS 模型，支持自然语音生成与情绪表现强度调节。
- [IndexTTS](https://github.com/index-tts/index-tts) ⭐ ~25.6k - 工业级零样本可控 TTS，支持精细情绪表达控制与短音频角色音色克隆。
- [CosyVoice](https://github.com/QwenAudio/CosyVoice) ⭐ ~24.8k - 多语种流式语音生成全栈模型，支持参考音色克隆与指令化韵律控制。
- [Pipecat](https://github.com/pipecat-ai/pipecat) ⭐ ~17.8k - 用于构建实时语音与多模态对话智能体管线的开源 Python 框架。
- [LiveKit Agents](https://github.com/livekit/agents) ⭐ ~15.6k - 面向实时音视频通信房间的低延迟语音/视觉 AI 智能体框架。
- [Moshi](https://github.com/kyutai-labs/moshi) ⭐ ~11.7k - Kyutai 开源的端到端全双工语音对话基座模型，内置 Mimi 实时流式神经音频编解码器。
- [TEN Framework](https://github.com/TEN-framework/ten-framework) ⭐ ~11.3k - 低延迟实时音视频对话 AI 智能体编排框架，原生支持轮次打断检测与数字人扩展。

---

## 开源模型

适合本地优先与自托管 Personal Agent 的开源权重基座模型、全模态模型与语音识别模型。

- [Qwen4（`Qwen4-35B-A3B`）](https://huggingface.co/Qwen/Qwen4-35B-A3B) - Apache-2.0 多模态 MoE 模型（35B 总参 / 3B 激活、1M 上下文、原生文本/图像/视频），开箱支持 Ollama、llama.cpp 与 vLLM。
- [Qwen3-Omni（`Qwen3-Omni-30B-A3B-Instruct`）](https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct) - 原生全模态 MoE 模型，同时理解文本、音频、图像与视频并实时流式输出语音。
- [Cohere Command A+](https://huggingface.co/CohereLabs/command-a-plus-05-2026-bf16) - Apache-2.0 稀疏 MoE 模型（218B 总参 / 25B 激活），原生支持视觉输入、多语种推理与强工具调用能力。
- [Cohere Transcribe 2.0](https://huggingface.co/CohereLabs/cohere-transcribe-2.0) - 开源权重 2B 多语种语音识别（ASR）模型（另含 450M Nano 版），支持词级时间戳，适合本地语音智能体。
- [DeepSeek-V4.1-Flash](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) - 长视野多模态 MoE 模型（1M 上下文），擅长视觉理解与电脑操作等长链路 Agent 任务。
- [Gemma 4](https://huggingface.co/google/gemma-4-26B-A4B-it) - Apache-2.0 开源权重多模态模型家族（含稠密版与 26B-A4B MoE 版），支持思考模式与工具调用，适合本地部署。
- [GLM-5.3-Flash](https://huggingface.co/zai-org/GLM-5.3-Flash) - 原生多模态 MoE 模型（320B 总参 / 18B 激活），支持可调推理预算与智能体工具执行。
- [MiniCPM-V / MiniCPM-o](https://github.com/OpenBMB/MiniCPM-V) ⭐ ~27.3k - 面向端侧设备优化的开源多模态模型家族，支持在本地直接实现看、听与实时交互。

---

## 虚拟形象与动作驱动

Live2D/VRM 渲染、实时视频数字人、口型同步、表情动作控制以及虚拟形象与大模型的桥接工具。

- [LiveTalking](https://github.com/lipku/LiveTalking) ⭐ ~12k - 实时交互式流媒体数字人驱动引擎，支持低延迟音频驱动实时形象输出。
- [MuseTalk](https://github.com/TMElyralab/MuseTalk) ⭐ ~7.3k - 实时高帧率音频驱动口型同步模型，广泛集成于各类开源数字人管线。
- [three-vrm](https://github.com/pixiv/three-vrm) ⭐ ~2.4k - 在 Three.js Web 应用中加载、驱动与控制 VRM 3D 虚拟形象的核心库。
- [ChatdollKit](https://github.com/uezo/ChatdollKit) ⭐ ~1.3k - Unity SDK，将 3D 模型转化为可对话智能体，支持语音、表情与肢体动作同步。
- [AIAvatarKit](https://github.com/uezo/aiavatarkit) ⭐ ~713 - 快速搭建对话式虚拟形象的通用框架，打通语音识别、对话推理与语音合成。

---

## 社区与精选列表

- [awesome-ai-companion](https://github.com/DasterProkio/awesome-ai-companion) ⭐ ~1.4k - 活跃更新的开源 AI 伴侣、桌宠、长期记忆与主动聊天项目大全。
- [Awesome AI VTubers](https://github.com/proj-airi/awesome-ai-vtubers) ⭐ ~542 - AI 虚拟主播相关项目、语音模型、工具链与社区资源精选清单。
- [awesome-agentic-ai-waifus](https://github.com/yuri-os/awesome-agentic-ai-waifus) ⭐ ~10 - 聚焦开源优先、具身智能体向 AI 伴侣框架与工具链的资源索引。

---

## 如何贡献

欢迎参与贡献！提交 PR 前请先阅读 [CONTRIBUTING.zh-CN.md](CONTRIBUTING.zh-CN.md)。

## 许可协议

本清单采用 [CC0-1.0](LICENSE) 许可协议发布。
