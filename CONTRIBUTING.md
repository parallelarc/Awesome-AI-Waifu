# Contributing to Awesome AI Waifu

[中文指南](CONTRIBUTING.zh-CN.md)

## Inclusion Criteria

Submit open-source, self-hostable applications, frameworks or components that help build embodied, persona-driven personal agents. Explain what the project lets a user do. Curated lists should point readers to relevant open projects.

## Out of Scope

- Closed-source commercial apps and promotions for paid SaaS.
- Chat websites that only wrap a model API.
- NSFW or 18+ romance products.
- Marketing copy, rankings and unsupported claims.

## Choose one category

1. **Personal Agent Runtimes** cover orchestration, tools, skills and OS or messaging integrations.
2. **Embodied Companion Agents** are applications for interacting with a persistent character.
3. **Memory & Identity** covers long-term recall, persona and agent state.
4. **Realtime Voice & Multimodal** covers speech models and streaming audio or video pipelines.
5. **Avatar & Embodiment** covers rendering, animation, expressions and lip sync.
6. **Community & Curated Lists** collects directories and community resources.

## Submit a change

Update [README.md](README.md) and [README.zh-CN.md](README.zh-CN.md) together. Use the same category, position, name, canonical URL and star count in both. Translate the description. Use one line per entry and list each URL once.

```markdown
- [Name](https://github.com/owner/repo) ⭐ ~<stars> - Concise description
```

Replace `<stars>` with a count such as `618`, `52.4k` or `151k`. End archived entries with `(archived)` in English and `（已归档）` in Chinese. Flag outdated resources explicitly.

Open the link, check that the project fits the list and run the local validator before opening a PR.

```sh
python3 scripts/sync_repos.py --validate-pr
```
