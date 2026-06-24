# Example: Journal selection

## Input
```
我的影像AI诊断准确性meta分析写好了：
- 25篇研究，CT/MRI深度学习模型诊断脑肿瘤
- Bivariate model: pooled sensitivity 0.91 (0.87-0.94), specificity 0.88 (0.83-0.92)
- I² = 85%, substantial heterogeneity
- QUADAS-2: mostly unclear ROB
- 没有做GRADE
- PRISMA-DTA compliant
投什么期刊？
```

## Expected output shape

```text
投稿定位
- 文章类型：DTA systematic review and meta-analysis
- 核心卖点：较大样本量(25篇)，双模态(CT+MRI)，PRISMA-DTA合规
- 最大短板：高异质性未充分解释，QUADAS-2 mostly unclear，无GRADE

期刊梯队
| 梯队 | 期刊 | 匹配理由 | 需要补强 | 风险 |
|---|---|---|---|---|
| Tier 2 | European Radiology | 接受影像DTA MA，中等异质性可接受 | 补充亚组分析解释异质性 | 中等 |
| Tier 2 | Radiology: AI | AI主题匹配，方法学要求高 | 需完善QUADAS-2，AI-specific signaling questions | 中高 |
| Tier 2 | eClinicalMedicine | 开放获取，接受影像AI MA | 建议加GRADE | 中等 |
| Tier 3 | Academic Radiology | 方法论导向，接受较小scope | 较少补强需求 | 低 |
| Tier 3 | Systematic Reviews | MA方法论期刊，接受任何临床领域 | 较少补强需求 | 低 |

投稿前修改建议
1. 补充亚组分析(CT vs MRI, CNN vs Transformer)解释异质性
2. 完善QUADAS-2评估：减少unclear，补充AI-specific signaling questions
3. 考虑加GRADE或说明为何未做
4. 加95% prediction region

不建议冲刺
- The Lancet Digital Health / Nature Medicine：需要prospective evidence，reader study，或临床implementation。回顾性DTA MA不具备。
- Radiology：异质性太高，QUADAS-2质量不够。
```

## Forbidden behavior
- Do not recommend Tier 1 journals for a high-heterogeneity mostly-unclear-ROB MA
- Do not claim GRADE is optional without the caveat that reviewers may ask for it
- Do not rank only by impact factor
