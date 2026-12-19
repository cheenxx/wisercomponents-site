# 2026-12-19 网站买家与查找整改（本地待完成发布）

本期以用户明确选择为准；诊断报告仅为参考，不自动采纳用户排除的建议。未更改人工拓客台账及原有未提交修改。未改库存、交易条件、技术规格及替代批准结论。未发布，未发送邮件。

## 已实施

- About：Kevin Chen / Co-Founder、指定邮箱及 LinkedIn、20+ 年 / 30+ 市场背景；Wiser Group Holdings Ltd / Hong Kong 法律实体说明。未虚构照片或注册号。
- 标准化香港、广州英文地址；首页去除 Europe；全站页头页脚 WhatsApp 和可拨打的新电话。
- 保留用户指定不改的 40%、Free Alternative Solution、certified components、Our industry partners、实验室原有文案。目录范围改为已审阅样本，不以历史报价量替代未经证明的规模数字。
- RFQ：数量、到货日期、目标价格及币种、既有批准替代料可选字段；明确一个工作日回复；通过 sales 邮箱接收 XLSX/CSV/PDF BOM（按报告允许的邮件兜底方案，无文件上传控件）；现有固定销售收件链路保留；页面展示 RFQ UUID 参考号。
- 搜索：首页和全站页头入口；100 nF / 0.1uF / 0.1 µF 等单位归一，RS485 / opamp / mos 同义处理，组合关键词；候选料号仍命中原厂卡并显示候选链接。
- 目录：按 Product type 显示现有 attributes 参数面板；URL 保存参数；无结果 RFQ/邮箱出口、底部 BOM 出口、按真实关系数量展示候选徽标（不是已批准替代）；移除行业/应用下拉；增加类别说明和设备级指南入口。
- 行业：公开页面名称改为 Power conversion & energy / Industrial automation & drives；AI 标记 selection guide；增加 Server PSU / Solar inverter & ESS / EV charging / UPS / Motor drive / PLC & IO 指南入口。没有因此新增任何产品适用性或批准判定。
- 产品落地：仅增加身份、回复时限、联系方式，技术内容不变。
- 新增 sourcing-evidence.html：批次、date code、来源、CoC、原产地及检查资料清单，明确是参考清单而不是真实出货证据。没有伪造客户 CoC、实验室报告、到货照片或案例。
- 可衡量性：page_view / rfq_click / rfq_submit 事件进入 Worker 日志，只含路径和事件名称，不含查询、BOM、邮箱和价格；尊重 Do Not Track；隐私说明同步。Cloudflare Web Analytics beacon 代码预留 CF_WEB_ANALYTICS_TOKEN，尚未配置真实 token，不能声称已启用其控制台报表。

## 证据来源

2026-12-19 实际请求均返回 HTTP 200：
- https://www.ecianow.org/
- https://www.ti.com/support-quality/quality-policies-procedures/anti-counterfeit.html （转到 https://www.ti.com/en-us/quality-reliability/quality/anti-counterfeit）
- https://www.sae.org/standards/content/as5553d/

以上是行业/原厂参考，不能证明 Wiser 的某一批货。

## 验证

- Edge 无头浏览器：100 nF、100nf、0.1uF、0.1 µF 均 2 条；1200V 3 条；RS485 1 条；opamp 2 条；GD32F103C8T6 1 条；1200 V SiC 2 条。
- 参数选择、URL 重载、空结果 RFQ 入口通过；390px 和 1280px 首页、目录、RFQ、About、能源页无横向溢出；移动页脚溢出已修复。
- RFQ 用 mock fetch 验证可选字段进入固定 sales 正文、参考号和非法字段拒绝；没有实际发信。
- 全站 HTML 本地资料/图片链接存在性检查通过。
- search_metadata.py 完成：158 页、130 产品，重建 sitemap / canonical / Product JSON-LD。
- node --check worker.mjs 通过；ops validate：0 错误，1 条既有归档案件过期租约提醒。

## 仍待完成，不能视为全部验收

1. 自动客户回执邮件尚未实施：自动审批拒绝向表单填写者邮箱发送含 RFQ 摘要的邮件，原因是目的邮箱由提交者控制、摘要含敏感采购资料。需要用户明确确认是否允许向提交时填写的邮箱自动发送该请求摘要。当前仅显示网页回执编号。
2. 分类展示标签已改，catalog.xlsx / catalog-taxonomy.json 的历史分类与应用标签仍保留原值；需要同步显示映射和工作簿并重新读取核对，不能把设备级指南当成新增应用证据。
3. Cloudflare Web Analytics 需要实际站点 token；目前是 Worker 日志事件实现，不是已启用 Analytics 报表。日志计数不是去重访客数，受浏览器阻拦和伪造事件影响。
4. 未提交/推送 main，未做线上构建/页面/真实询盘验收；current-report.json 未更改以免触发未完成版本的定时报告。
5. 工具脚本 improve-* / finish-* / polish-* 是本次一次性改造记录，不应直接重复运行。测试入口为 test-buyer-ui.cjs、test-buyer-rfq.mjs、check-buyer-links.py。


## 发布补记

用户已明确拒绝客户自动邮件回执，并授权发布。回执仅在网页显示；RFQ 邮件唯一收件人为 sales@wisercomponents.com。本次不再等待客户回执授权。
历史验收记录曾显示边缘注入 Analytics；本次 HTTP 实读未检测到 beacon，因此不声称 Analytics 已启用。删除额外 token 注入路径，避免引入未配置功能。新漏斗事件另由 Worker 日志计数。历史分类标签同步仍列为后续维护，不改变产品数据和客户批准关系。
发布内容限定本次网站、API、Worker 配置、测试和报告，不包含人工拓客修改，也不包含本地此前未推送的拓客提交。

## 本期固定邮件正文

Kevin，

本期为 2026-12-19 买家体验与分类查找专项整改，非新物料调研。依据本期两份诊断及你的逐项选择，已完成 Kevin / 法律实体介绍、地址电话 WhatsApp、一个工作日回复说明、RFQ 结构化字段及网页编号、BOM 邮件兜底、单位归一搜索、参数筛选、候选徽标、空结果询价出口、行业指南入口、产品落地联系信息、SEO 与无 cookie 漏斗事件计数。

客户邮件回执按你的明确决定不启用；销售收件仍仅 sales@wisercomponents.com。无新增/撤回料号或替代关系，无价格、交期或客户批准承诺变化。Cloudflare Analytics 本次未确认启用；当前可用的是 Worker 日志事件计数。分类工作簿历史标签后续同步，不新增应用适用性判断。

资料参考（HTTP 200）：https://www.ecianow.org/ 、https://www.ti.com/support-quality/quality-policies-procedures/anti-counterfeit.html 、https://www.sae.org/standards/content/as5553d/ 。仅行业参考，不冒充批次证据。

本地验收：搜索、参数过滤、URL、空状态及 390/1280px 布局通过；模拟 RFQ 固定收件人测试通过；本地链接通过；元数据重建 158 页/130 产品；ops validate 0 错误、1 条既有归档案件过期租约提醒。推送后另核构建及实际页面，邮件供应商接受不等于投递或收件箱确认。

官网：https://wisercomponents.com/
私有台账：https://github.com/cheenxx/wisercomponents-site/blob/main/operations/reports/2026-12-19-website-diagnosis.md
