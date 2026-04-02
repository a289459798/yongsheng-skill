# 安装说明

## 作为本地 skill 使用

如果目标环境支持 skill 目录加载，可以把整个仓库当作一个 skill 目录使用。

### 项目内安装

```bash
cd $(git rev-parse --show-toplevel)
mkdir -p .claude/skills
cp -R live/yongsheng-skill .claude/skills/yongsheng-skill
```

### 全局安装

```bash
mkdir -p ~/.claude/skills
cp -R /absolute/path/to/yongsheng-skill ~/.claude/skills/yongsheng-skill
```

## Python 依赖

```bash
cd yongsheng-skill
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## 当前范围

当前仓库主要提供：

- 项目结构
- 数据模型
- prompt 设计
- 示例人格资产
- 基础脚本骨架

它还不是完整可运行产品，后续需要补：

- 真正的数据连接器
- 向量存储
- 语音克隆引擎
- 在线对话服务
