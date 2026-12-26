# 2026-12-26 供应研究复核

研究窗口：2026-12-24 至 2026-12-26（上海）。本期在上一期141条主档基础上复核，不将历史或品类级信号认定为新增MPN短缺。

## 实际取得的市场信号

- Sourceability，2026-10-14原文：https://sourceability.com/post/q3-2026-lead-time-report-highlights 。本期HTTP200。原文指出AI需求延伸至电源转换、高容/高压MLCC和模拟器件；同时明确MCU没有普遍短缺、供应取决于厂商/架构/封装。日期早于本研究窗口，只能沿用背景。
- Fusion Worldwide，2026-12-22原文：https://info.fusionww.com/blog/the-greensheet-december-2026 。本期HTTP200。AI电源及高端服务器MLCC有选择性压力；普通无源器件供应差异很大。所列风险分值为分析估计，不是原厂评级、库存或成交数据。原文提到部分模拟/MCU/电源器件2027年1月可能涨价，为报告/预测，未给本清单完整订货号的有效报价。日期早于窗口，不能写成本期新发生。
- TrendForce，2026-08-18原文：https://www.trendforce.com/news/2026/08/18/news-mlcc-lead-times-diverge-as-high-end-products-stretch-to-5-10-months-on-ai-demand-tightness-may-extend-into-2027/ 。本次HTTP403；上期保存有可访问原文。本期不能称已重新核实全文。
- 本次一般网页检索未返回足以支持12月24–26日新型号级短缺结论的原始公告；没有用不相关搜索摘要填充证据。

## 三渠道

先复核上期11颗新增料及电源核心7颗，再加AMC1306M05DWVR/UCC256404DDBR，共20个完整订货号×DigiKey/Mouser/Future Electronics，60次全部HTTP403。详见distribution-access.json。

另按工程审核的既有亚洲候选关系，检查20个原厂完整订货号×三渠道，详见candidate-distribution-access.json。每条保留UTC时间、请求URL、地区口径及失败信息；币种、数量阶梯、包装量、库存、价格、交期全部为空，因为没有可比实时数据。访问拒绝不等于零库存、无报价或长期无上架，也不能计算价差或供货变化。

## 结论与发布建议

目前没有足够证据把这20个既有候选关系列为“全球最紧缺且已证实可替代”的20种物料。应保存逐料号核查及工程差异，公开页面仅保留产品事实和需应用验证的候选，不新增缺货/价格/库存承诺。客户用量没有订单/BOM证据，不能推算成实际采购量。不同地区/包装/量阶没有可比成交数据，价差不计算。完整订货号的原厂PCN/PDN和现行生命周期不能由上述市场报告推定。

本研究代理未更改Excel、生产网页、发布状态或邮件正文；由主代理整合审核与发布记录。
