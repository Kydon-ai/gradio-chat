# LangGraph + Gradio 自动界面生成示例

本项目展示如何使用 LangGraph 构建工作流节点，并自动从图结构生成 Gradio 界面。

## 安装依赖

```bash
pip install langgraph gradio
```

## 示例说明

### 示例 1: 基础问答机器人 (basic_chatbot.py)

演示如何：
- 定义多个 LLM 节点
- 使用条件边实现路由
- 自动从 StateGraph 生成界面

### 示例 2: 多步骤处理流水线 (multi_step_pipeline.py)

演示如何：
- 构建包含多个处理步骤的图
- 节点之间传递复杂状态
- 生成带有进度显示的界面

### 示例 3: 动态界面生成器 (dynamic_ui_generator.py)

核心功能：
- 分析 LangGraph 图结构
- 自动推断输入/输出组件
- 动态生成对应的 Gradio 界面

## 运行示例

```bash
# 示例 1: 基础聊天机器人
python basic_chatbot.py

# 示例 2: 多步骤流水线
python multi_step_pipeline.py

# 示例 3: 动态界面生成器
python dynamic_ui_generator.py
```
