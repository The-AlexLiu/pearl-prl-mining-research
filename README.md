# Pearl PRL Mining Research

这是一个面向非技术用户的 PEARL / PRL 挖矿机会复盘资料库，重点解释：

- PEARL 为什么在 2026 年 5 月下旬出现短期挖矿套利窗口
- PoW、PoUW、PRL、矿池、难度、滑点等基础概念
- 从 GPU 挖矿到卖币、再到法币出金的完整链路
- 只有招商银行卡或 VISA 卡时的出金路径与风险
- 5 月下旬使用 RTX 4090 云 GPU 的成本和利润估算方法
- 以后如何监控类似机会

> 注意：这不是投资建议，也不是操作建议。阿里云官方声明禁止使用云服务从事虚拟货币挖矿等活动，使用云服务挖矿存在账号、实例、资金和合规风险。

## 核心结论

PEARL 的赚钱机会不是因为它一定有长期价值，而是短时间内同时满足了几个条件：

| 条件 | 作用 |
|---|---|
| 新主网、新叙事 | 2026-04-27 主网上线，AI compute + PoW 叙事带来关注 |
| Together AI 合作 | 市场认为项目有一定真实背书 |
| RTX 4090/5090 可挖 | 社区 miner 让消费级 GPU 能参与 |
| 早期难度较低 | 同一张 GPU 能分到更多 PRL |
| PRL 价格较高 | 5 月下旬社区模型常按 1.3-1.4 USDT/PRL 估算 |
| 有卖出通道 | SafeTrade 等交易所提供 PRL/USDT 市场 |
| 云 GPU 租金滞后 | 租卡成本短时间低于挖矿产值 |

简单公式：

```text
单卡净利润 =
单卡挖到的 PRL × PRL 卖出价
- 云 GPU 租金
- 矿池费
- 交易费
- 滑点
- 提币/出金费用
```

当 `单卡每小时产值 > 单卡每小时租金 + 各类摩擦成本` 时，就有套利窗口。

## 项目结构

```text
.
├── README.md
├── data
│   ├── cashout_fee_matrix.csv
│   └── prl_4090_late_may_model.csv
├── docs
│   ├── cashout-cmb-visa.md
│   ├── glossary.md
│   ├── mining-process.md
│   ├── opportunity-watchlist.md
│   └── sources.md
└── scripts
    └── estimate_profit.py
```

## 5 月下旬 RTX 4090 模型

根据公开社区复盘和媒体报道，5 月下旬常见估算参数如下：

| 参数 | 参考值 |
|---|---:|
| PRL 价格 | 1.3-1.4 USDT |
| 4090 每小时产值 | 约 0.7 USDT |
| 4090 租金 | 0.4-0.7 USDT/小时 |
| 矿池费 | 1%-5%，部分池更高 |
| SafeTrade PRL/USDT 交易费 | 约 0.1%，下单前以页面为准 |
| 滑点 | 小额可能 0.5%-2%，大额可能更高 |

示例：100,000 RMB 资金，按 1 USDT = 7.1 RMB，运行 14 天：

```bash
python3 scripts/estimate_profit.py --capital-rmb 100000 --days 14 --rent-usdt-hour 0.5
```

输出会估算可租 GPU 数量、总成本、总收入和净利润。

## 风险提示

| 风险 | 说明 |
|---|---|
| 合规风险 | 阿里云等云服务可能禁止虚拟货币挖矿 |
| 币价风险 | PRL 价格下跌会直接压缩收益 |
| 难度风险 | 算力涌入后，单卡产币下降 |
| 流动性风险 | 小交易所盘口浅，大额卖出滑点高 |
| 提现风险 | SafeTrade 等小交易所可能出现充值、提现、维护延迟 |
| 矿工程序风险 | 部分 miner 闭源，存在安全风险 |
| 税务风险 | 挖矿收入和卖币收益可能需要申报 |

## 下一步怎么用

1. 先读 [术语解释](docs/glossary.md)。
2. 再看 [挖矿完整流程](docs/mining-process.md)。
3. 如果关心出金，读 [招商银行卡 / VISA 卡出金路径](docs/cashout-cmb-visa.md)。
4. 用 [机会监控清单](docs/opportunity-watchlist.md) 判断以后是否有类似窗口。
5. 用 `scripts/estimate_profit.py` 按自己的租卡价格、币价、滑点做复算。
6. 所有历史判断都需要结合 [资料来源](docs/sources.md) 重新核实。
