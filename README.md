# 永生.SKILL

`永生.SKILL` 是一个数字人格 skill 框架，目标是通过文本、录音、关系记忆、时间线和边界规则，尽可能高保真地复刻一个人的说话方式、互动节奏和判断倾向。

它不是普通聊天机器人，也不是单纯的提示词模板。它的核心是：

- 人格资产仓库
- 关系感知运行时
- 多模态声音复刻
- 纠偏与治理闭环

## 参考来源

这个仓库的工程组织方式明确参考了 `同事.SKILL / colleague-skill` 的思路，尤其是：

- skill 作为仓库入口
- `prompts/` 分层
- `tools/` 分层
- 文档驱动的生成与维护方式

但 `永生.SKILL` 不是“同事代理”的直接翻版，而是在这个基础上继续扩展成“数字人格系统”。

相比 `同事.SKILL`，这里额外把以下能力提升为核心结构：

- `relationship`
- `memory timeline`
- `voice`
- `boundary`
- `governance`

一句话说：

`同事.SKILL` 更像“可调用的数字同事”。
`永生.SKILL` 更像“长期存在的人格资产仓库 + 运行时人格引擎”。

## 当前状态

这是第一版仓库骨架，已经包含：

- skill 入口文件
- prompts 分层结构
- schemas
- 示例人格资产
- 基础导入与运行时脚本
- 文档骨架

## 目录总览

```text
yongsheng-skill/
├── SKILL.md
├── README.md
├── INSTALL.md
├── requirements.txt
├── docs/
├── prompts/
├── tools/
├── schemas/
├── personas/
├── examples/
└── tests/
```

## 设计重点

与普通 persona skill 相比，这个项目额外强调：

- `relationship`
  不同对象下说话方式不同

- `memory`
  共同记忆和人生时间线决定真实感

- `voice`
  声音不只是音色，还包括语速、停顿和情绪

- `boundary`
  不会说什么，和会怎么回避，同样重要

- `governance`
  授权、撤回、审计和高风险场景限制是系统内建能力

## 推荐开发顺序

1. 完善 `schemas/`
2. 完善 `personas/<slug>/` 示例资产
3. 细化 `prompts/runtime/`
4. 补充 importers/processors
5. 接入真实存储和语音链路

## 注意

这个项目默认把“像真人”和“安全治理”同时当成一级目标。
不要在未明确授权的情况下采集或复刻特定个体。
