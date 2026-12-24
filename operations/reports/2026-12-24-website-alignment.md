# 2026-12-24 网站定位与物料对齐发布报告

## 本期固定邮件正文

Kevin，

本期为 2026-12-24 紧缺料 sourcing 定位与行业/物料对齐专项更新，依据你指定的诊断报告执行。研究窗口为上次产品核查 2026-12-13 至上海 2026-12-24，网站体验基线为 2026-12-19 已发布版本。本次现场原厂/渠道核查日为 2026-12-24。明确排除 HBM、服务器 DRAM/NAND/SSD，不拓客、不发客户邮件。

一、已完成
物料主档由130条增至141条，新增11个完整订货号、64条参数与22条技术资料链接；补齐既有130条行业导航标签，增加141条行业对齐复核记录，保留附件评分与应用限制。既有替代关系及主档历史保留，未新增客户批准或替代结论。inventory-template.csv只同步行业标签，其数量、状态、ready_date及其它字段保持不变。
新增料号：
- Texas Instruments UCC28070PWR：Two-phase interleaved CCM PFC controller；Two-phase interleaved CCM; 30–300 kHz; 20-pin TSSOP (PW)。
- Texas Instruments LM5069MM-2/NOPB：9–80 V hot-swap controller；9–80 V; Automatic restart; 10-pin VSSOP (DGS)。
- Texas Instruments INA240A1PWR：PWM-rejecting current-sense amplifier；−4 to +80 V; 20 V/V; 2.7–5.5 V。
- Texas Instruments ADS131M04IPWR：Four-channel simultaneous-sampling ADC；4 simultaneous differential inputs; 24 bit; 64 kSPS。
- Texas Instruments TPS92512DGQR：42 V buck LED driver；4.5–42 V; Up to 2.5 A; 100 kHz–2 MHz。
- Texas Instruments UCC28740D：Optocoupled CV/CC flyback controller；CV / CC; 700 V; 100 kHz。
- Winbond W25Q256JVFIQ：256 Mbit Quad-SPI NOR flash；256 Mbit (32 MB); 2.7–3.6 V; Standard / Dual / Quad SPI。
- Winbond W25Q256JVEIQ：256 Mbit Quad-SPI NOR flash；256 Mbit (32 MB); 2.7–3.6 V; Standard / Dual / Quad SPI。
- KYOCERA AVX TCJD107M025R0040E：100 µF 25 V polymer tantalum capacitor；100 µF; ±20%; 25 V。
- KYOCERA AVX 22201C226MAT2A：22 µF 100 V X7R MLCC；22 µF; 100 V; ±20%。
- KYOCERA AVX 12105C106MAT2A：10 µF 50 V X7R MLCC；10 µF; 50 V; ±20%。

网页：重写AI数据中心电源链、加厚工业自动化；新增电力系统保护计量和LED驱动/照明电源页；电力电子旗舰保留既有应用并增加焊接、逐应用日期/来源观察；新增5个选型集合页和独立sourcing watch。首页落实英文定位，移除smart vehicles/robots及accelerator-core叙事。联动分类搜索、参数筛选、行业/厂家索引、图片、原厂资料、canonical、Product JSON-LD和sitemap。Component supply watch仍只在首页。
图片采用6颗TI原厂精确封装渲染、AVX原厂系列图及Winbond原厂封装图，明确不是供货实物照片。

二、工程差异
GD32F103RBT6的SRAM由既有错误64KB更正为20KB，依据GD32F103xx Rev3.1 (Dec2024) p8，连同产品、比较表、主档参数和taxonomy同步。C8T6透明对照表说明ST/GD/Geehy分别72/108/96MHz；VDD分别2.0–3.6/2.6–3.6/2.0–3.6V，振荡器引脚复用亦不同。候选须重新验证，无pin-to-pin/drop-in或客户已批准声明。
低压钽/聚合物用于适当辅助轨；50V电容不可直接接54V母线。22µF/100V新增采用原厂矩阵支持的2220封装，另补1210的10µF/50V；不虚构22µF/50V/1210组合。NOR为同一Winbond 256Mb系列的SOIC16和WSON8两个订货号，不是两品牌第二源，也不是Octal SPI。GaN、1500/1700V和大电流模块继续作为架构观察；电解/磁件/连接器仅配套询盘；汽车仍按单，非主线。

三、供应证据及趋势
Sourceability 2026-10-14、Fusion 2026-12-22和TrendForce 2026-08-18原文均可访问，支持选择性品类压力，不能直接证明新增MPN缺货。
11料号×DigiKey/Mouser/Future共33条渠道检查：30条HTTP403、3条失败。访问失败不等于零库存、无报价或无上架；本期无法形成地区/币种/阶梯量/包装一致的库存、价格或交期比较，无法确定相对上期的实际供货变化。TI动态占位与JSON信息存在冲突，未将其标为缺货。公开页面不刊价格、数量、第三方交期数字或库存保证。
C3M0030090K与IMW120R045M1XKSA1继续保留原2026-12-13原厂生命周期核查及既有设计用途；没有当作本期新短缺结论或仍有效的最后下单窗口。

四、验证与待办
Excel导出后重新读取并逐格核对：旧值仅允许行业标签及GD32 SRAM变更，新增行与网页一致。全部产品主键/关联/本地链接/图片/资料/元数据核查；搜索、旧搜索兼容、行业过滤、参数筛选及390/1280px布局通过。node --check worker.mjs通过。ops validate为0错误，1条原有归档案件租约提醒，不属于本次新增问题。
待办：销售逐询盘确认库存/批次/原厂或渠道可追溯性；工程师按具体应用验证候选；更高容值MLCC、多品牌256Mb/Octal、GaN/高压模块按客户需求继续核查。没有编造库存、需求量或批准记录。
发布后另核Workers Builds及生产页面。邮件“供应商接受”“已投递”“收件箱确认”分开记录，本正文固定使用wisercomponents-report-2026-12-24幂等键，不因重试改写。

原厂来源：
- https://datasheets.kyocera-avx.com/TCJ.pdf
- https://datasheets.kyocera-avx.com/X7RDielectric.pdf
- https://www.mouser.com/datasheet/2/949/w25q256jv_spi_revg_08032017-1489574.pdf
- https://www.ti.com/lit/ds/symlink/ads131m04.pdf
- https://www.ti.com/lit/ds/symlink/ina240.pdf
- https://www.ti.com/lit/ds/symlink/lm5069.pdf
- https://www.ti.com/lit/ds/symlink/tps92512.pdf
- https://www.ti.com/lit/ds/symlink/ucc28070.pdf
- https://www.ti.com/lit/ds/symlink/ucc28740.pdf
- https://www.ti.com/product/ADS131M04/part-details/ADS131M04IPWR
- https://www.ti.com/product/INA240/part-details/INA240A1PWR
- https://www.ti.com/product/LM5069/part-details/LM5069MM-2/NOPB
- https://www.ti.com/product/TPS92512/part-details/TPS92512DGQR
- https://www.ti.com/product/UCC28070/part-details/UCC28070PWR
- https://www.ti.com/product/UCC28740/part-details/UCC28740D
- https://www.winbond.com/hq/product/code-storage-flash-memory/serial-nor-flash/?__locale=en&partNo=W25Q256JV

市场来源：
- https://sourceability.com/post/q3-2026-lead-time-report-highlights
- https://info.fusionww.com/blog/the-greensheet-december-2026
- https://www.trendforce.com/news/2026/08/18/news-mlcc-lead-times-diverge-as-high-end-products-stretch-to-5-10-months-on-ai-demand-tightness-may-extend-into-2027/

官网：https://wisercomponents.com/
AI电源链：https://wisercomponents.com/industry-ai
工业自动化：https://wisercomponents.com/industry-industrial
保护计量：https://wisercomponents.com/industry-metering
LED电源：https://wisercomponents.com/industry-lighting
观察：https://wisercomponents.com/shortage-watch
私有台账：https://github.com/cheenxx/wisercomponents-site/blob/main/operations/catalog.xlsx
本期报告：https://github.com/cheenxx/wisercomponents-site/blob/main/operations/reports/2026-12-24-website-alignment.md

## 内部证据路径

- operations/research/2026-12-24-alignment/research-summary.md
- operations/research/2026-12-24-alignment/engineering-review.md
- operations/research/2026-12-24-alignment/distribution-access.json
- operations/research/2026-12-24-alignment/release-audit.json
- operations/research/2026-12-24-alignment/ui-check.json

发布与邮件最终状态见同目录 2026-12-24-website-alignment-deployment.json（完成后本地记录）。
