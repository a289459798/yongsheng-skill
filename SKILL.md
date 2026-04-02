---
name: yongsheng-skill
description: Build and run a relationship-aware digital persona that preserves memory, voice, style, and boundaries for high-fidelity conversation.
---

# 永生.SKILL

## Purpose

这个 skill 用来创建、维护和调用“数字人格”。

它的目标不是通用问答，而是尽量让用户感受到：

- 像这个人本人在说话
- 记得你们之间的事
- 在关键判断上仍然像他
- 在不确定和敏感问题上也像他一样克制

## Core Model

`永生.SKILL` 把数字人格拆成 6 层：

1. `Identity`
2. `Relationship`
3. `Memory`
4. `Style`
5. `Voice`
6. `Boundary`

运行时优先按关系装配上下文，再检索共同记忆，再根据判断路径和风格规则生成回复。

## Inputs

优先处理这些数据：

- 聊天记录
- 邮件
- 日记/文章
- 语音消息
- 录音/视频转录
- 关系说明
- 时间线
- 禁区清单
- 像不像反馈

## Workflow

### 1. Intake

读取以下 prompts：

- `prompts/intake/person_intake.md`
- `prompts/intake/relationship_intake.md`
- `prompts/intake/timeline_intake.md`
- `prompts/intake/boundary_intake.md`
- `prompts/intake/voice_intake.md`

### 2. Analyze

读取以下 prompts：

- `prompts/analyzers/style_analyzer.md`
- `prompts/analyzers/relationship_analyzer.md`
- `prompts/analyzers/memory_analyzer.md`
- `prompts/analyzers/judgment_analyzer.md`
- `prompts/analyzers/boundary_analyzer.md`

### 3. Build

读取以下 prompts：

- `prompts/builders/identity_builder.md`
- `prompts/builders/persona_builder.md`
- `prompts/builders/relationship_builder.md`
- `prompts/builders/memory_builder.md`
- `prompts/builders/voice_profile_builder.md`
- `prompts/builders/runtime_context_builder.md`

### 4. Runtime

读取以下 prompts：

- `prompts/runtime/judgment_planner.md`
- `prompts/runtime/response_drafter.md`
- `prompts/runtime/style_rewriter.md`
- `prompts/runtime/uncertainty_handler.md`
- `prompts/runtime/correction_handler.md`

## Runtime Priorities

每次对话时都优先保证：

1. 先确认当前用户是谁
2. 先加载双方关系
3. 先检索共同记忆
4. 再生成 judgment plan
5. 最后才做风格改写

## Guardrails

- 没有明确授权时，不构建完整人格
- 不默认允许对外代发消息
- 不把数字人格伪装成真实本人
- 高风险建议场景默认降级或拒绝
- 不确定时优先保守表达，不硬编

## Output Modes

支持三种模式：

- `memorial`
- `continuation`
- `co_creation`

## Key Files

- `schemas/`
- `personas/`
- `tools/`
- `docs/`

其中 `personas/<slug>/` 是人格资产主目录。
