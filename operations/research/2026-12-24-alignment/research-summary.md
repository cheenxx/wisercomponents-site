# 2026-12-24 网站补料原厂证据与渠道核查

本次为行业功能覆盖补料，不是确认11个料号全部短缺。没有新增替代关系或客户批准结论。完整结构化产品资料见 `new-products.json`，三渠道33次核查见 `distribution-access.json`，原厂页面提取见 `ti-evidence.json`。

## 可用于目录的11个订货号

| 订货号 | 原厂核验要点 | 原厂依据 |
|---|---|---|
| UCC28070PWR | 双相交错CCM PFC；30–300 kHz；TSSOP20；−40至125°C；ACTIVE | https://www.ti.com/product/UCC28070/part-details/UCC28070PWR |
| LM5069MM-2/NOPB | 9–80 V热插拔/浪涌与外置MOSFET功率限制；自动重启；VSSOP10；−40至125°C；ACTIVE | https://www.ti.com/product/LM5069/part-details/LM5069MM-2/NOPB |
| INA240A1PWR | 共模−4至80 V，增益20 V/V，电源2.7–5.5 V；TSSOP8；−40至125°C；非隔离；ACTIVE | https://www.ti.com/product/INA240/part-details/INA240A1PWR |
| ADS131M04IPWR | 4通道同步采样24位ADC，最高64 kSPS；TSSOP20；−40至125°C；计量/断路器应用；ACTIVE | https://www.ti.com/product/ADS131M04/part-details/ADS131M04IPWR |
| TPS92512DGQR | DC输入4.5–42 V，最高2.5 A buck LED驱动；HVSSOP10 PowerPAD；−40至125°C；ACTIVE | https://www.ti.com/product/TPS92512/part-details/TPS92512DGQR |
| UCC28740D | CV/CC反激控制；内置700 V启动开关（不是输入额定值）；SOIC7；−40至125°C；ACTIVE | https://www.ti.com/product/UCC28740/part-details/UCC28740D |
| W25Q256JVFIQ | 256 Mbit/32 MB；2.7–3.6 V；Quad SPI最高133 MHz；SOIC16 300mil；工业温度−40至85°C；QE固定为1 | Winbond Rev.G，2017-08-03，印刷p89–90/PDF p90–91： https://www.mouser.com/datasheet/2/949/w25q256jv_spi_revg_08032017-1489574.pdf |
| W25Q256JVEIQ | 同上；WSON8 8×6 mm，非同封装替代关系 | 同一份Winbond原厂PDF，完整订货表明确列出；原厂系列页 https://www.winbond.com/hq/product/code-storage-flash-memory/serial-nor-flash/?__locale=en&partNo=W25Q256JV |
| TCJD107M025R0040E | KYOCERA AVX导电聚合物钽100µF 25 V ±20%，40mΩ@100kHz；D7343-31；最高125°C须按手册降额 | https://datasheets.kyocera-avx.com/TCJ.pdf ，TDS-PTNO-0027 Rev19，PDF p1订货规则（#=R为7英寸无铅卷盘）、p7额定表 |
| 22201C226MAT2A | KYOCERA AVX X7R 22µF 100 V ±20%，2220，5.70×5.00mm，厚度最大3.30mm | https://datasheets.kyocera-avx.com/X7RDielectric.pdf ，TDS-SMDMLCC-0028 Rev6，PDF p1编码、p4矩阵；已渲染核对列位 |
| 12105C106MAT2A | KYOCERA AVX X7R 10µF 50 V ±20%，1210，3.30×2.50mm，厚度最大2.79mm | 同一X7R手册PDF p1、p4；容量低于报告举例22µF，但补充了1210/50V实证覆盖 |

被动件按原厂订货规则和明确额定组合建档，精确容差/端接选项及当前可供性仍须原厂确认。22µF100V须注意较大2220封装和DC bias，不是服务器认证或容量在偏压下不衰减的承诺。不能凭编码推造矩阵中空白的22µF50V组合。

## 三渠道核查结论

观察时间为2026-12-24 UTC（每条完整时间戳在JSON）。11个完整订货号各查DigiKey、Mouser、Future Electronics，共33条。Mouser11条、Future11条及DigiKey8条返回403；DigiKey另外3条请求失败。全部属于**访问受阻/无法取得实时数据**，不是无报价、零库存或长期无上架的证据。未取得同币种/同数量阶梯/同包装可比报价；库存、交期、币种、阶梯量、包装量、价格字段均留空，不能计算价差或与上期变化。

TI详情页面静态文本混有Out of stock、Log in、Not available占位。family页型号级JSON中INA240A1PWR、ADS131M04IPWR、TPS92512DGQR标InStock，与详情静态占位冲突；另三颗标OutOfStock。这些状态没有地区/量级/实时结算确认，不能用作全球短缺判断，也不复制价格至公开网站。原始摘录保留 `ti-product-images.json`，该文件含内部价格信息，仅内部保存。

未取得本次新增料号的可证实、带日期原厂短缺公告或PCN/PDN证据。TI六颗产品页显示ACTIVE；这不等于已证实长期不变的供货保障。其余原厂PDF的有效型号信息不等于实时生命周期状态。

## 市场引用复核

以下三个原文全部HTTP200，正文日期与附件一致，且支持“选择性、按品类/型号核查的供应压力”这一概括。公开页只用定性信息与日期、链接，不刊第三方交期/价格。

- Sourceability，2026-10-14：https://sourceability.com/post/q3-2026-lead-time-report-highlights 。AI需求向电源转换、电容、控制器扩散，同时明确MCU并非普遍短缺。
- Fusion Worldwide，2026-12-22：https://info.fusionww.com/blog/the-greensheet-december-2026 。AI power/high-end MLCC为select parts风险，评级属于分析估计，不是制造商评级或其库存。
- TrendForce News，2026-08-18：https://www.trendforce.com/news/2026/08/18/news-mlcc-lead-times-diverge-as-high-end-products-stretch-to-5-10-months-on-ai-demand-tightness-may-extend-into-2027/ 。区分标准MLCC和高端MLCC，原文引用二手报道，不能套到新加AVX具体料号。

正文摘录和观察日志分别在 `*-market.txt` 和 `market-source-access.json`。

## 图片与未采纳项

- 六颗TI原厂family页面的型号级Product JSON-LD给出对应封装图URL，见 `ti-product-images.json`。封装渲染图不是Wiser实物库存照片。family og:image有些是功能框图，优先用型号级image。
- TCJ及X7R原厂PDF有封装示意，可从PDF裁剪并注明原厂尺寸示意，不能伪称实物照片。
- Murata详情页HTTP200但为空JS壳；PIM403；TDK403；KEMET已重定向YAGEO空JS壳，未获得所试完整料号参数。未将猜测的Murata/TDK/KEMET料号发布。
- 所试UCC24612DBVR/UCC246121DBVR/UCC24610DBVR详情URL404，未收录。
- Macronix完整订货号数据手册URL未核验，未收录。用Winbond两种已由原厂订货表明确列出的封装覆盖≥256Mb缺口，但不宣称多厂第二源。
- GaN、1500/1700 V模块、HBM/DRAM/NAND/服务器SSD、汽车前装均未新增。电解/磁件/连接器仅可作配套询盘，不进入本次主目录。
