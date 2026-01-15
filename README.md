施工中，主要就是个有记忆rag、能更新对事物认识和自我认知、能记住人、有情绪（？）的智能体，在self.json改初始设定（不过她会自己改自我认知哦），留了action接口可以定义一些行为用作助手（？），还是用来角色扮演的好。
做这个的原因：酒馆ai总是忘记重要的事，简直不是人（确信），想养一只电子宠物（？）老婆（？），看到了neuro（？）
消耗可能很高，最好用低耗模型喵

# 以下都是让ai编的八股

# Luma 智能对话系统

Luma是一个具有记忆、情感和认知能力的智能AI对话系统，能够进行自然流畅的对话，并持续学习和更新对用户和世界的理解。

## 功能特性

- **智能对话**：基于大语言模型的自然语言理解和生成
- **长期记忆**：存储重要对话事件，支持时间衰减和重要性评分
- **短期记忆**：维护最近3条对话上下文
- **情感系统**：7种情绪维度（开心、难过、生气、害怕、好奇、热情、无聊），根据对话动态变化
- **关键词理解**：自动提取关键词并持续更新理解
- **用户认知**：跟踪和理解不同用户的特征和偏好
- **自我认知**：持续更新对自身的理解和观点

## 项目结构

```
LuMa2/
├── utils/                  # 工具类
│   ├── __init__.py
│   └── utils.py           # LLM调用、提示词生成、JSON解析
├── components/            # 组件
│   ├── __init__.py
│   ├── user_components.py      # 用户信息获取、关键词提取、关键词查找
│   ├── memory_components.py    # 记忆匹配、回复生成、短期记忆更新
│   ├── update_components.py    # 长期记忆生成、状态更新、知识更新
│   └── cognitive_components.py # 认知更新、用户认知更新
├── data/                 # 数据存储
│   ├── long_term_memory.json   # 长期记忆数据库
│   ├── keywords.json           # 关键词数据库
│   ├── user.json              # 用户信息数据库
│   ├── self.json              # 自我认知数据库
│   ├── state.json             # 系统状态数据库
│   └── short_term_memory.json # 短期记忆数据库
├── prompt/               # 提示词模板
│   ├── extract_keywords.txt
│   ├── generate_response.txt
│   ├── update_long_term_memory.txt
│   ├── update_state.txt
│   ├── update_keywords_understanding.txt
│   ├── update_self_understanding.txt
│   └── update_user_understanding.txt
├── logs/                # 日志文件
├── workflow.py          # 工作流逻辑和talk_to_Luma接口
├── Luma.py            # 控制台入口
├── clear_memory.py    # 记忆清空工具
├── test_interface.py  # 接口测试脚本
└── requirements.txt   # 依赖文件
```

## 安装

### 环境要求

- Python 3.8+
- pip

### 安装步骤

1. 克隆或下载项目到本地

2. 创建虚拟环境（推荐）
```bash
python -m venv venv
```

3. 激活虚拟环境
```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

4. 安装依赖
```bash
pip install -r requirements.txt
```

## 使用方式

### 1. 控制台模式

直接运行Luma.py进入交互式对话：

```bash
python Luma.py
```

按照提示输入用户ID，然后开始对话。输入`quit`或`exit`退出对话。

### 2. 接口调用

在Python代码中调用`talk_to_Luma`接口：

```python
from workflow import talk_to_Luma

# 发送消息
response = talk_to_Luma("user_123", "你好，我是新用户")
print(response)
```

### 3. 测试接口

运行测试脚本验证系统功能：

```bash
python test_interface.py
```

## 工作流程

Luma的对话处理流程如下：

1. **用户输入处理**：接收用户输入和用户ID
2. **记忆更新**（非首次对话）：
   - 更新长期记忆
   - 更新系统状态
   - 更新关键词理解
3. **关键词提取**：从用户输入中提取关键词
4. **关键词理解**：查找或创建关键词理解
5. **记忆匹配**：从长期记忆中匹配相关记忆（Top 3）
6. **回复生成**：基于所有上下文生成回复
7. **短期记忆更新**：将当前对话添加到短期记忆
8. **认知更新**（每3轮对话）：
   - 更新自我认知
   - 更新用户认知

## 情绪系统

Luma维护7种情绪维度，每种情绪值范围为0.0-1.0：

| 情绪类型 | 说明 |
|---------|------|
| happy | 开心 |
| sad | 难过 |
| angry | 生气 |
| fear | 害怕 |
| curiosity | 好奇 |
| enthusiasm | 热情 |
| boredom | 无聊 |

情绪值会根据对话内容和回忆的记忆动态变化。在生成回复时，情绪值会被转换为文字描述：

- 0.25 - 0.5：有点xx
- 0.5 - 0.75：感到xx
- 0.75 - 1.0：非常xx

例如：情绪值为0.6的happy会被描述为"感到开心"。

## 记忆管理

### 清空记忆

使用`clear_memory.py`工具清空不同类型的记忆：

```bash
python clear_memory.py
```

按照提示选择要清空的记忆类型：
- 1. all - 清空所有记忆
- 2. long_term - 清空长期记忆
- 3. short_term - 清空短期记忆
- 4. keywords - 清空关键词库
- 5. users - 清空用户信息
- 6. state - 重置系统状态

### 记忆格式

**长期记忆**（long_term_memory.json）：
```json
{
  "time": "2026-01-15 20:48:58",
  "content": "记忆内容",
  "emotion": {"happy": 0.5, "sad": 0.3, ...},
  "importance": 0.5,
  "recent_called": "2026-01-15 20:49:29",
  "vector": []
}
```

**短期记忆**（short_term_memory.json）：
```json
[
  {"content": "用户名说:用户输入\n我说:我的回复"}
]
```

**关键词**（keywords.json）：
```json
{
  "name": "关键词",
  "understanding": "关键词的理解"
}
```

## 配置

### API配置

在`utils/utils.py`中配置LLM API：

```python
client = genai.Client(
    api_key="your_api_key",
    vertexai=True,
    http_options={
        "base_url": "https://api.openai-proxy.org/google"
    },
)
```

### 模型配置

默认使用`gemini-2.5-flash-lite`模型，可在各组件中修改。

## 提示词模板

提示词模板存放在`prompt/`目录下，每个文件对应一个任务：

- `extract_keywords.txt` - 关键词提取
- `generate_response.txt` - 回复生成
- `update_long_term_memory.txt` - 长期记忆生成
- `update_state.txt` - 状态更新
- `update_keywords_understanding.txt` - 关键词理解更新
- `update_self_understanding.txt` - 自我认知更新
- `update_user_understanding.txt` - 用户认知更新

模板使用`{{key}}`格式作为占位符，系统会自动填充相应内容。

## 日志

所有LLM调用的输入输出都会记录在`logs/`目录下：

- `extract_keywords.log` - 关键词提取日志
- `generate_response.log` - 回复生成日志
- `update_long_term_memory.log` - 长期记忆更新日志
- `update_state.log` - 状态更新日志
- `update_keywords_understanding.log` - 关键词理解更新日志
- `update_self_understanding.log` - 自我认知更新日志
- `update_user_understanding.log` - 用户认知更新日志

## 常见问题

### Q: 如何重置系统？

A: 运行`python clear_memory.py`，选择清空所有记忆。

### Q: 如何修改API密钥？

A: 编辑`utils/utils.py`文件，修改`api_key`参数。

### Q: 如何调整情绪敏感度？

A: 在`workflow.py`中的`emotion_to_text`函数中调整阈值。

### Q: 短期记忆为什么只保留3条？

A: 这是系统设计，保持最近3条对话以平衡上下文和性能。可在`update_short_term_memory`函数中修改。

## 技术栈

- Python 3.8+
- Google Generative AI SDK
- NumPy
- JSON

## 许可证

本项目仅供学习和研究使用。

## 联系方式

如有问题或建议，欢迎提出Issue。
