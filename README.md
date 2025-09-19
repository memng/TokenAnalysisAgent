<p align="center">
  <img src="assets/TauricResearch.png" style="width: 60%; height: auto;">
</p>

<div align="center" style="line-height: 1;">
  <a href="https://arxiv.org/abs/2412.20138" target="_blank"><img alt="arXiv" src="https://img.shields.io/badge/arXiv-2412.20138-B31B1B?logo=arxiv"/></a>
  <a href="https://discord.com/invite/hk9PGKShPK" target="_blank"><img alt="Discord" src="https://img.shields.io/badge/Discord-TradingResearch-7289da?logo=discord&logoColor=white&color=7289da"/></a>
  <a href="./assets/wechat.png" target="_blank"><img alt="WeChat" src="https://img.shields.io/badge/WeChat-TauricResearch-brightgreen?logo=wechat&logoColor=white"/></a>
  <a href="https://x.com/TauricResearch" target="_blank"><img alt="X Follow" src="https://img.shields.io/badge/X-TauricResearch-white?logo=x&logoColor=white"/></a>
  <br>
  <a href="https://github.com/TauricResearch/" target="_blank"><img alt="Community" src="https://img.shields.io/badge/Join_GitHub_Community-TauricResearch-14C290?logo=discourse"/></a>
</div>

<div align="center">
  <!-- Keep these links. Translations will automatically update with the README. -->
  <a href="https://www.readme-i18n.com/TauricResearch/TradingAgents?lang=de">Deutsch</a> | 
  <a href="https://www.readme-i18n.com/TauricResearch/TradingAgents?lang=es">Español</a> | 
  <a href="https://www.readme-i18n.com/TauricResearch/TradingAgents?lang=fr">français</a> | 
  <a href="https://www.readme-i18n.com/TauricResearch/TradingAgents?lang=ja">日本語</a> | 
  <a href="https://www.readme-i18n.com/TauricResearch/TradingAgents?lang=ko">한국어</a> | 
  <a href="https://www.readme-i18n.com/TauricResearch/TradingAgents?lang=pt">Português</a> | 
  <a href="https://www.readme-i18n.com/TauricResearch/TradingAgents?lang=ru">Русский</a> | 
  <a href="https://www.readme-i18n.com/TauricResearch/TradingAgents?lang=zh">中文</a>
</div>

---

# CryptoTradingAgents: 基于TradingAgents的加密货币智能交易框架

> 🎉 **CryptoTradingAgents** 正式发布！这是基于原版TradingAgents框架的二次开发版本，专门针对加密货币市场进行了优化和增强。
>
> 🚀 **主要改进**：
> - ✨ 新增加密货币TOKEN深度分析功能
> - 🔄 集成币安API实时数据源
> - 🧠 支持DeepSeek模型进行中文分析
> - 🌏 全面中文化的分析报告和交互界面

<div align="center">
<a href="https://www.star-history.com/#TauricResearch/TradingAgents&Date">
 <picture>
   <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=TauricResearch/TradingAgents&type=Date&theme=dark" />
   <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=TauricResearch/TradingAgents&type=Date" />
   <img alt="TradingAgents Star History" src="https://api.star-history.com/svg?repos=TauricResearch/TradingAgents&type=Date" style="width: 80%; height: auto;" />
 </picture>
</a>
</div>

<div align="center">

🚀 [TradingAgents](#tradingagents-framework) | ⚡ [Installation & CLI](#installation-and-cli) | 🎬 [Demo](https://www.youtube.com/watch?v=90gr5lwjIho) | 📦 [Package Usage](#tradingagents-package) | 🤝 [Contributing](#contributing) | 📄 [Citation](#citation)

</div>

## CryptoTradingAgents 框架介绍

CryptoTradingAgents 是基于原版TradingAgents的加密货币专用多智能体交易框架，专门针对数字货币市场的特点进行了深度优化。通过部署专业的LLM驱动智能体团队：包括基本面分析师、情感分析专家、技术分析师、交易员和风险管理团队，平台能够协同评估加密货币市场状况并做出智能交易决策。

### 🚀 核心特性

- **🪙 加密货币专业分析**：专门针对TOKEN、DeFi项目、NFT等数字资产的深度分析
- **📊 币安API集成**：实时获取最新的加密货币交易数据和市场信息  
- **🧠 DeepSeek模型支持**：集成国产大模型，提供更优质的中文分析能力
- **🌏 全中文分析报告**：所有分析报告和交互界面均为中文，更适合中文用户
- **💬 智能体协作讨论**：多个专业智能体通过动态讨论确定最优交易策略

<p align="center">
  <img src="assets/schema.png" style="width: 100%; height: auto;">
</p>

> ⚠️ **重要声明**：CryptoTradingAgents框架仅供研究和学习目的使用。加密货币交易存在高风险，交易表现可能因多种因素而异，包括所选择的语言模型、模型参数、交易周期、数据质量等不确定因素。本框架不构成任何金融、投资或交易建议。请在使用前充分了解加密货币市场风险。

我们的框架将复杂的加密货币交易任务分解为专业化角色，确保系统实现稳健、可扩展的市场分析和决策方法。

### 📊 分析师团队
- **基本面分析师**：评估加密货币项目的技术基础、团队背景、代币经济学和生态发展，识别内在价值和潜在风险
- **情感分析师**：分析社交媒体、加密社区和公众情绪，使用情感评分算法评估短期市场情绪和FOMO/FUD指标
- **新闻分析师**：监控全球加密货币新闻、监管动态和宏观经济指标，解读事件对数字货币市场的影响
- **技术分析师**：运用专业技术指标（如MACD、RSI、布林带等）检测加密货币交易模式并预测价格走势

<p align="center">
  <img src="assets/analyst.png" width="100%" style="display: inline-block; margin: 0 2%;">
</p>

### 🔍 研究团队
- 包含看多和看空两类研究员，他们批判性地评估分析师团队提供的见解。通过结构化辩论，平衡加密货币投资的潜在收益与固有风险，特别关注数字货币市场的高波动性特征。

<p align="center">
  <img src="assets/researcher.png" width="70%" style="display: inline-block; margin: 0 2%;">
</p>

### 💼 交易智能体
- 综合分析师和研究员的报告，做出明智的加密货币交易决策。基于全面的市场洞察，确定交易时机和仓位大小，特别适应数字货币市场的24/7交易特性。

<p align="center">
  <img src="assets/trader.png" width="70%" style="display: inline-block; margin: 0 2%;">
</p>

### 🛡️ 风险管理与投资组合经理
- 持续评估投资组合风险，通过评估加密货币市场波动性、流动性和其他风险因素进行动态调整。风险管理团队评估并调整交易策略，向投资组合经理提供评估报告以做最终决策。
- 投资组合经理批准/拒绝交易提案。如获批准，订单将发送至币安交易所执行。

<p align="center">
  <img src="assets/risk.png" width="70%" style="display: inline-block; margin: 0 2%;">
</p>

## 🚀 安装和CLI使用

### 安装

克隆CryptoTradingAgents项目：
```bash
git clone https://github.com/TauricResearch/TradingAgents.git
cd TradingAgents
```

创建虚拟环境：
```bash
conda create -n cryptotradingagents python=3.13
conda activate cryptotradingagents
```

安装依赖：
```bash
pip install -r requirements.txt
```

### 🔧 必需的API配置

您需要配置币安API来获取加密货币数据：
```bash
export BINANCE_API_KEY=$YOUR_BINANCE_API_KEY
export BINANCE_SECRET_KEY=$YOUR_BINANCE_SECRET_KEY
```

配置AI模型API：
```bash
# OpenAI API
export OPENAI_API_KEY=$YOUR_OPENAI_API_KEY

# DeepSeek API（推荐用于中文分析）
export DEEPSEEK_API_KEY=$YOUR_DEEPSEEK_API_KEY
```

可选的补充数据源：
```bash
# CoinGecko API（用于补充市场数据）
export COINGECKO_API_KEY=$YOUR_COINGECKO_API_KEY

# 新闻和社交媒体API
export NEWSAPI_KEY=$YOUR_NEWSAPI_KEY
export REDDIT_CLIENT_ID=$YOUR_REDDIT_CLIENT_ID
export REDDIT_CLIENT_SECRET=$YOUR_REDDIT_CLIENT_SECRET
export REDDIT_USER_AGENT="CryptoTradingAgents/1.0"
```

### CLI使用

您可以直接运行CLI来开始加密货币分析：
```bash
python -m cli.main
```
您将看到一个界面，可以选择要分析的加密货币、日期范围、AI模型、研究深度等。

支持的加密货币示例：
- BTC (比特币)
- ETH (以太坊) 
- BNB (币安币)
- ADA (卡尔达诺)
- SOL (Solana)
- DOGE (狗狗币)
- 等等...

<p align="center">
  <img src="assets/cli/cli_init.png" width="100%" style="display: inline-block; margin: 0 2%;">
</p>

An interface will appear showing results as they load, letting you track the agent's progress as it runs.

<p align="center">
  <img src="assets/cli/cli_news.png" width="100%" style="display: inline-block; margin: 0 2%;">
</p>

<p align="center">
  <img src="assets/cli/cli_transaction.png" width="100%" style="display: inline-block; margin: 0 2%;">
</p>

## 📦 CryptoTradingAgents包使用

### 实现细节

我们使用LangGraph构建CryptoTradingAgents，确保框架的灵活性和模块化。我们在实验中使用`o1-preview`和`gpt-4o`作为深度思考和快速思考的LLM。但为了测试目的，我们推荐使用`gpt-4o-mini`和`deepseek-chat`来节省成本，因为我们的框架会进行**大量的**API调用。

### Python使用方法

要在代码中使用CryptoTradingAgents，您可以导入`tradingagents`模块并初始化`TradingAgentsGraph()`对象。`.propagate()`函数将返回一个决策。您可以运行`main.py`，这里也有一个快速示例：

```python
from tradingagents.graph.trading_graph import TradingAgentsGraph
from tradingagents.default_config import DEFAULT_CONFIG

ta = TradingAgentsGraph(debug=True, config=DEFAULT_CONFIG.copy())

# 前向传播分析比特币
_, decision = ta.propagate("BTC", "2024-05-10")
print(decision)
```

您也可以调整默认配置来设置自己选择的LLM、辩论轮数等。

```python
from tradingagents.graph.trading_graph import TradingAgentsGraph
from tradingagents.default_config import DEFAULT_CONFIG

# 创建自定义配置
config = DEFAULT_CONFIG.copy()
config["deep_think_llm"] = "deepseek-chat"  # 使用DeepSeek模型
config["quick_think_llm"] = "gpt-4o-mini"  # 使用不同的模型
config["max_debate_rounds"] = 3  # 增加辩论轮数
config["online_tools"] = True # 使用在线工具或缓存数据
config["language"] = "chinese"  # 设置中文分析
config["data_source"] = "binance"  # 使用币安数据源

# 使用自定义配置初始化
ta = TradingAgentsGraph(debug=True, config=config)

# 前向传播分析以太坊
_, decision = ta.propagate("ETH", "2024-05-10")
print(decision)
```

### 支持的加密货币

```python
# 主流加密货币分析示例
crypto_symbols = ["BTC", "ETH", "BNB", "ADA", "SOL", "DOGE", "MATIC", "DOT"]

for symbol in crypto_symbols:
    _, decision = ta.propagate(symbol, "2024-05-10")
    print(f"{symbol} 分析结果: {decision}")
```

> 对于`online_tools`，我们建议在实验中启用它们，因为它们提供对实时数据的访问。智能体的离线工具依赖于我们**Tauric TradingDB**的缓存数据，这是我们用于回测的精选数据集。我们目前正在完善这个数据集，并计划很快与我们即将推出的项目一起发布。敬请期待！

您可以在`tradingagents/default_config.py`中查看完整的配置列表。

## 🤝 贡献

我们欢迎社区的贡献！无论是修复错误、改进文档还是建议新功能，您的意见都有助于使这个项目变得更好。如果您对这一研究领域感兴趣，请考虑加入我们的开源金融AI研究社区[Tauric Research](https://tauric.ai/)。

### 如何贡献

1. **Fork** 本项目
2. 创建您的功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交您的更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 打开一个 **Pull Request**

### 贡献领域

- 🔧 新的加密货币交易所API集成
- 📊 更多技术指标和分析工具
- 🤖 新的AI模型支持
- 🌐 多语言支持改进
- 📝 文档和示例改进
- 🐛 Bug修复和性能优化

## 📄 引用

如果您发现*CryptoTradingAgents*对您有帮助，请引用我们的工作 :)

```
@misc{xiao2025tradingagentsmultiagentsllmfinancial,
      title={TradingAgents: Multi-Agents LLM Financial Trading Framework}, 
      author={Yijia Xiao and Edward Sun and Di Luo and Wei Wang},
      year={2025},
      eprint={2412.20138},
      archivePrefix={arXiv},
      primaryClass={q-fin.TR},
      url={https://arxiv.org/abs/2412.20138}, 
}
```

## 📄 许可证

本项目基于原TradingAgents框架进行二次开发，遵循相同的开源许可证。

## ⚠️ 免责声明

CryptoTradingAgents仅供教育和研究目的使用。加密货币交易具有高风险，可能导致重大财务损失。使用本框架进行实际交易前，请：

- 充分了解加密货币市场风险
- 咨询专业的财务顾问
- 仅投资您能承受损失的资金
- 在模拟环境中充分测试策略

开发者不对使用本框架造成的任何财务损失承担责任。
