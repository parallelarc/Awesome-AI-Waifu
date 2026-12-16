# Awesome AI Waifu

<p align="center">
  <a href="https://awesome.re"><img src="https://img.shields.io/badge/Awesome-list-blue?style=for-the-badge" alt="Awesome"></a>
  <a href="http://creativecommons.org/publicdomain/zero/1.0/"><img src="https://img.shields.io/badge/License-CC0%201.0-lightgrey?style=for-the-badge" alt="License: CC0-1.0"></a>
  <a href="README.md"><img src="https://img.shields.io/badge/README-English-blue?style=for-the-badge" alt="English"></a>
  <a href="CONTRIBUTING.zh-CN.md"><img src="https://img.shields.io/badge/PRs-welcome-brightgreen?style=for-the-badge" alt="PRs Welcome"></a>
</p>

收录用于构建 **AI Waifu** 的开源项目——在这里，我们将 AI Waifu 定义为 **Personal Agent 的一种形态**：由用户本地自主掌控、具备人格连续性与多模态具身交互能力的个人智能体（Embodied, Persona-Driven Personal Agent）。

> 📅 **最后更新时间**: 2026-12-16 · ⚠️ Star 数通过 GitHub Actions 自动同步。

## 目录

- [作为 Personal Agent 的 AI Waifu](#作为-personal-agent-的-ai-waifu)
- [智能体底座与行动层](#智能体底座与行动层)
- [全栈伴侣型 Personal Agent](#全栈伴侣型-personal-agent)
- [长期记忆与状态层](#长期记忆与状态层)
- [实时语音与多模态管道](#实时语音与多模态管道)
- [虚拟形象与动作驱动](#虚拟形象与动作驱动)
- [社区与精选列表](#社区与精选列表)
- [如何贡献](#如何贡献)
- [许可协议](#许可协议)

---

## 作为 Personal Agent 的 AI Waifu

AI Waifu 不是简单的聊天套壳或商业恋爱 App，而是**叠加了持续人格、长期记忆、多模态具身形象与真实行动能力的 Personal Agent**，并且运行在用户自己掌控的开源基础设施之上。

```text
┌──────────────────────────────────────────────────────────┐
│  虚拟形象与多模态具身    (Live2D / VRM / 语音 / 视觉)      │
├──────────────────────────────────────────────────────────┤
│  长期记忆与身份连续性    (人设 / 情景记忆 / 知识图谱)      │
├──────────────────────────────────────────────────────────┤
│  Personal Agent 底座     (工具调用 / Skills / IM 渠道)     │
├──────────────────────────────────────────────────────────┤
│  本地优先与用户主权      (开源自托管 / 数据与权限归己)      │
└──────────────────────────────────────────────────────────┘
```

| 支柱 | 在 Personal Agent 中的作用 |
| --- | --- |
| **行动能力（Agency）** | 经用户授权调用工具、MCP/技能，参与操作系统自动化、游戏协作与即时通讯任务。 |
| **记忆与身份（Memory & Identity）** | 在跨会话中维持稳定人设，持续沉淀用户偏好、事实档案与共同经历。 |
| **多模态具身（Embodiment）** | 融合实时语音（STT/TTS/S2S）、屏幕/摄像头视觉感知与 Live2D/VRM 表情动作驱动。 |
| **本地主权（Local Sovereignty）** | 优先采用开源可自托管组件，由用户完全掌控模型、记忆存储与工具权限。 |

本列表同时覆盖全栈伴侣型智能体应用，以及各技术分层可自由组合的开源组件。

---

## 智能体底座与行动层

Personal Agent 的“大脑与手脚”：本地优先编排、多平台消息接入、技能自演化与工具执行。

- [OpenClaw](https://github.com/openclaw/openclaw) ⭐ ~396k - 本地优先的个人 AI 助手底座，支持 50+ 即时通讯平台、语音交互、实时画布与丰富的技能生态。
- [Hermes Agent](https://github.com/NousResearch/hermes-agent) ⭐ ~273k - Nous Research 开源的自演化个人智能体，内置学习闭环、跨平台消息接入与可复用技能沉淀。
- [LangChain](https://github.com/langchain-ai/langchain) ⭐ ~151k - 通用智能体工程框架，用于组合大模型推理、检索记忆与工具调用工作流。
- [AstrBot](https://github.com/AstrBotDevs/AstrBot) ⭐ ~48.5k - 支持多即时通讯平台、多模型后端与丰富插件体系的开源个人 Agent 助手框架。

---

## 全栈伴侣型 Personal Agent

将人格设定、实时语音、虚拟形象、长期记忆与行动能力融为一体的开源伴侣型应用。

- [AIRI](https://github.com/moeru-ai/airi) ⭐ ~52.4k - 自托管、用户自主掌控的数字生命伴侣，支持实时语音、VRM/Live2D 形象以及 Minecraft/Factorio 等游戏互动。
- [SillyTavern](https://github.com/SillyTavern/SillyTavern) ⭐ ~36.8k - 面向进阶用户的角色对话前端，完整支持角色卡、世界书、插件扩展及各类本地/云端模型后端。
- [Open-LLM-VTuber](https://github.com/Open-LLM-VTuber/Open-LLM-VTuber) ⭐ ~15.3k - 可完全离线运行的跨平台 Live2D 伴侣，支持免提语音打断、屏幕/摄像头视觉感知、MCP 工具与 Letta 记忆。
- [Fay](https://github.com/xszyou/Fay) ⭐ ~13.7k - 开源数字人 Agent 框架，可将 2.5D/3D、桌面与移动端数字人连接至大模型及外部业务流程。
- [Project N.E.K.O.](https://github.com/Project-N-E-K-O/N.E.K.O) ⭐ ~3.4k - 开源伙伴 Agent 平台，集实时语音视觉、长期记忆、Live2D/3D 形象、游戏陪伴与插件市场于一体。
- [Super Agent Party](https://github.com/heshengtao/super-agent-party) ⭐ ~2.9k - 自托管全能 AI 伴侣，将 Neuro-sama 风格的 VRM 形象与 OpenClaw 风格的 MCP 工具及自动化结合。
- [Soul of Waifu](https://github.com/jofizcd/Soul-of-Waifu) ⭐ ~1.5k - 桌面端 AI 伴侣应用，支持语音通话、2.5D/VRM/Live2D 形象、角色卡 v2、群聊房间与内置本地 GGUF 推理。
- [AITuberKit](https://github.com/tegnike/aituber-kit) ⭐ ~1.2k - 浏览器端 AI 角色交互套件，支持 VRM/Live2D 形象、多模态输入、直播接入与多款语音合成引擎。
- [z-waif](https://github.com/SugarcaneDefender/z-waif) ⭐ ~618 - 主打全本地自托管的 AI Waifu 系统，集成虚拟主播形象与语音陪伴交互。
- [AIwaifu](https://github.com/HRNPH/AIwaifu) ⭐ ~518 - 受 Neuro-sama 启发的可微调、可定制开源 AI Waifu 框架。
- [ai-waifu](https://github.com/JarikDem-Bot/ai-waifu) ⭐ ~158 - 结合虚拟主播形象与语音助手功能的语音交互 AI Waifu 项目。
- [WaifuOS](https://github.com/uezo/WaifuOS) ⭐ ~36 - 一站式 Waifu 角色与数字世界软件套件，集成对话、语音合成与数据持久化。

---

## 长期记忆与状态层

跨会话上下文、情景回忆、时序知识图谱与智能体自编辑状态管理。

- [Mem0](https://github.com/mem0ai/mem0) ⭐ ~70.6k - 即插即用的智能体记忆层，可从对话中持续抽取、更新并检索用户偏好与上下文。
- [Cognee](https://github.com/topoteretes/cognee) ⭐ ~34k - 开源智能体记忆 SDK，将文档与对话沉淀为可检索的长期知识图谱。
- [Graphiti](https://github.com/getzep/graphiti) ⭐ ~33.6k - 面向智能体的实时时序知识图谱引擎，用于追踪事实、实体与关系的动态演进。
- [Letta](https://github.com/letta-ai/letta) ⭐ ~25.7k - 有状态智能体平台（原 MemGPT），支持智能体自主管理和编辑长期记忆块。

---

## 实时语音与多模态管道

低延迟语音智能体管线与高表现力开源语音合成模型。

- [Fish Speech](https://github.com/fishaudio/fish-speech) ⭐ ~34.2k - 高质量多语种开源 TTS，支持零样本与少样本角色音色克隆。
- [Chatterbox](https://github.com/resemble-ai/chatterbox) ⭐ ~28.8k - Resemble AI 开源的高质量 TTS 模型，支持自然语音生成与情绪表现强度调节。
- [CosyVoice](https://github.com/QwenAudio/CosyVoice) ⭐ ~24.8k - 多语种流式语音生成全栈模型，支持参考音色克隆与指令化韵律控制。
- [Pipecat](https://github.com/pipecat-ai/pipecat) ⭐ ~17.8k - 用于构建实时语音与多模态对话智能体管线的开源 Python 框架。
- [LiveKit Agents](https://github.com/livekit/agents) ⭐ ~15.6k - 面向实时音视频通信房间的低延迟语音/视觉 AI 智能体框架。
- [Kokoro](https://github.com/hexgrad/kokoro) ⭐ ~10.8k - 仅 82M 参数的轻量高速开源权重 TTS 模型，适合本地低延迟语音合成。

---

## 虚拟形象与动作驱动

Live2D/VRM 渲染、表情动作控制以及虚拟形象与大模型的桥接工具。

- [three-vrm](https://github.com/pixiv/three-vrm) ⭐ ~2.4k - 在 Three.js Web 应用中加载、驱动与控制 VRM 3D 虚拟形象的核心库。
- [ChatdollKit](https://github.com/uezo/ChatdollKit) ⭐ ~1.3k - Unity SDK，将 3D 模型转化为可对话智能体，支持语音、表情与肢体动作同步。
- [AIAvatarKit](https://github.com/uezo/aiavatarkit) ⭐ ~713 - 快速搭建对话式虚拟形象的通用框架，打通语音识别、对话推理与语音合成。

---

## 社区与精选列表

- [Awesome AI VTubers](https://github.com/proj-airi/awesome-ai-vtubers) ⭐ ~542 - AI 虚拟主播相关项目、语音模型、工具链与社区资源精选清单。
- [awesome-agentic-ai-waifus](https://github.com/yuri-os/awesome-agentic-ai-waifus) ⭐ ~10 - 聚焦开源优先、具身智能体向 AI 伴侣框架与工具链的资源索引。
- [awesome-waifutech](https://github.com/corollari/awesome-waifutech) ⭐ ~5 - 早期 AI Waifu 技术资料合集，仅供历史参考（已过时）。

---

## 如何贡献

欢迎参与贡献！提交 PR 前请先阅读 [CONTRIBUTING.zh-CN.md](CONTRIBUTING.zh-CN.md)。

## 许可协议

本清单采用 [CC0-1.0](LICENSE) 许可协议发布。
