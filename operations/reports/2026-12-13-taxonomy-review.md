# Components 分类与行业覆盖审查

核查日期：上海 2026-12-13。范围：当前 components.html、catalog.js、三个行业页及 catalog.xlsx。性质：研究建议，尚未修改网站或工作簿分类。

## 结论

现有五类能够容纳当前已上架产品，但不能代表 AI/数据中心、电力电子、工业电子三个领域的完整核心 BOM。它们是精选目录的导航分组，不是行业覆盖证明。建议先调整为六个有实际物料支撑的类别，规范 Product family 的含义，并修复分类联动；缺少的物料类型应另行研究、补档，不能靠改标签声称已覆盖。

## 当前数据与覆盖

工作簿共130条物料，79条原厂、51条候选。Components展示79张原厂卡，候选通过原厂页的关系进入，不应把130当作页面独立产品卡数量。

| 当前类别 | 原厂 | 候选 | 判断 |
|---|---:|---:|---|
| Circuit protection | 11 | 11 | 当前实际只有TVS，未覆盖熔断器、MOV、GDT、PTC、ESD阵列等完整保护品类 |
| Power discretes | 11 | 7 | 有二极管、MOSFET、IGBT；尚非完整功率模块/IPM/GaN目录 |
| Analog & interface | 10 | 4 | 把电源转换、控制、驱动与信号链/接口混在一起，应拆出Power management |
| Capacitors | 42 | 24 | 陶瓷、钽、DC-link薄膜；不是电阻、电感、磁件等全部无源器件 |
| Memory & microcontrollers | 5 | 5 | 当前类型为MCU与SPI NOR；不能代表服务器处理器或DRAM/HBM等完整计算BOM |

原厂目录中，电容42款、TVS11款，合计53/79，约67%。当前产品结构明显偏向电容与瞬态保护。

| 领域 | 当前可支撑的范围 | 优先补充的核心物料方向 |
|---|---|---|
| AI & data centers | 目前行业页明确聚焦服务器/加速卡供电；有部分电容、整流器、MOSFET和辅助电源 | 多相PWM、DrMOS/智能功率级、热插拔/eFuse、48V输入变换、功率电感、聚合物电容、PMBus监测、连接器/保险丝。如果定位覆盖服务器整机，还需另列处理器、DRAM/HBM、时钟和高速互连等；不建议现在凭空建这些产品 |
| Power electronics | 已有SiC/IGBT、隔离驱动、隔离采样、PFC/LLC、DC-link电容及控制MCU | 高频变压器、PFC/输出电感、共模磁件、高压电解、X/Y安规电容、主回路熔断器/接触器、预充/制动电阻、功率模块；按六类设备及拓扑选择，不共用一张通用BOM |
| Industrial electronics | MCU、RS-485、TVS、辅助DC/DC及部分电机驱动链路 | 精密ADC/DAC/基准、PLC输入和高边输出驱动、4–20mA、CAN/Ethernet PHY、隔离通信/电源、编码器接口、传感器、继电器和端子 |

这些是功能覆盖缺口，尚不是新增可售SKU，也不构成紧缺判断。例如40V MOSFET不能因贴上AI标签就当作48V母线输入开关，必须核实所在变换级和电压余量。

## Product family 实际含义与建议

当前该下拉框来自物料表“产品子类”及卡片data-family，并不是原厂产品系列。它包含22个器件类型、技术和应用细分标签。真正的厂家系列通常是STM32、C2000、CoolMOS等。建议对外改名为 **Product type**，对内保持受控子类表；厂家系列未来作为独立可选字段，不与器件类型混用。

“材料/技术细分”本身不是错误：MLCC、钽电容、SiC MOSFET是行业常用叫法。问题在于同一父类下的划分是否清晰、是否重叠、是否有准确边界。尤其“32-bit MCUs”和“Real-time digital power MCUs”不是互斥层级；40V归Medium-voltage也没有本网站可解释的统一边界。

原厂交叉核查发现，TI确实使用Real-time digital power MCUs作为Microcontrollers下的更细一级，也将AMC1306M05放在Isolation → Isolated ADCs。因此不应把这些词本身说成错误或非行业用语；本网站的问题是抽取了不同深度的供应商标签并放在同一层。对AMC1306使用更具体的delta-sigma modulator名称，是为了说明其外部数字滤波要求，不是否定原厂的广义ADC分组。

建议规则：**Category → Product type** 为主导航；材料、额定值、封装、隔离、架构作为属性；行业/具体应用是可多选的独立标签。每个物料选一个主要器件类型，多个适用应用，且应用需说明适用条件。

## 推荐六类（按现有物料落地）

这是适合本网站的精选目录分组，不声称是所有分销商共享的一套强制标准。

| 建议类别 | 当前迁移方式 | 迁移后原厂/候选 |
|---|---|---|
| Circuit protection | 保留；TVS protection规范为TVS diodes | 11 / 11 |
| Power semiconductors | 从Power discretes更名，给后续功率模块留出明确上级 | 11 / 7 |
| Power management | 从Analog & interface拆出DC/DC、PFC、LLC、栅极驱动和隔离偏置模块 | 6 / 2 |
| Analog & interface | 保留放大器、数据转换/调制器、接口等信号链器件 | 4 / 2 |
| Capacitors | 保留；有实际SKU后再增加其他无源类别 | 42 / 24 |
| Embedded processing & memory | 从Memory & microcontrollers更名；MCU按功能统一，位宽/内核放属性 | 5 / 5 |

后续真正有合格料号后再开放Resistors、Inductors & transformers、Sensors、Connectors、Relays & contactors等入口。不要先显示空目录，也不要把它们勉强塞入Capacitors或Analog & interface。

## 22个现有子类的迁移建议

| 现标签 | 建议Product type | 上级类别 | 处理原则 |
|---|---|---|---|
| TVS protection | TVS diodes | Circuit protection | 用器件名，不用笼统保护功能 |
| Medium-voltage MOSFETs | Silicon MOSFETs | Power semiconductors | VDS改为数值属性；避免40V“中压”歧义 |
| SiC MOSFETs | SiC MOSFETs | Power semiconductors | 保留有采购意义的材料细分 |
| IGBTs | IGBTs | Power semiconductors | 分立/模块另设形态属性或后续子类 |
| Fast rectifiers | Fast-recovery rectifiers | Power semiconductors | 明确二极管恢复特征，trr仍需参数说明 |
| Schottky rectifiers | Silicon Schottky rectifiers | Power semiconductors | 与SiC材料分支区分；逐料核实材料 |
| SiC Schottky diodes | SiC Schottky diodes | Power semiconductors | 保留 |
| DC/DC regulators | DC/DC regulator ICs | Power management | 与完整电源模块区分 |
| Isolated gate drivers | Gate drivers | Power management | 隔离能力作为属性；已有产品均可保留isolated辅助标签 |
| PFC controllers | PFC controllers | Power management | CCM boost/Vienna/totem-pole为拓扑属性，不能互相泛化 |
| LLC controllers | LLC resonant controllers | Power management | 不扩称为DAB通用控制器 |
| Isolated DC/DC power modules | Isolated DC/DC modules | Power management | 模块形态与隔离属性保留 |
| Precision amplifiers | Precision amplifiers | Analog & interface | 精度/失调仍用数据表参数限定 |
| RS-485 transceivers | RS-485 transceivers | Analog & interface | 保留协议型细分 |
| Isolated amplifiers | Isolated amplifiers | Analog & interface | 保留，与数字调制器区分 |
| Isolated ADCs | Isolated delta-sigma modulators | Analog & interface | 当前唯一AMC1306M05需外部数字滤波；不是内含完整数字滤波的ADC，不能泛化为互换 |
| MLCC | Multilayer ceramic capacitors (MLCC) | Capacitors | 可保留缩写；介质/温度系数为属性 |
| MnO₂ tantalum | Tantalum capacitors | Capacitors | MnO₂/聚合物电解质放属性或进一步子类，避免以后两者混淆 |
| DC-link film capacitors | Film capacitors | Capacitors | DC-link作为用途标签；谐振/安规并非可替代应用 |
| 32-bit MCUs | Microcontrollers | Embedded processing & memory | 位宽、Cortex-M等内核为属性 |
| Real-time digital power MCUs | Microcontrollers | Embedded processing & memory | 与上一类合并；C28x/实时控制/数字电源为架构、能力或应用标签 |
| SPI NOR flash | SPI NOR flash | Embedded processing & memory | 保留；将来扩充SRAM/DRAM时分别建立类型 |

## 行业标签与筛选体验

原厂行业标签数量为AI 15、Power 47、Industrial 79；候选分别13、32、51。这是多标签集合，不能相加当作独立物料数。

- **Industrial当前没有筛选作用**：全部79原厂都带该标签，与All industries等效。应逐料补充PLC I/O、motor drive、industrial communication等实际应用及条件；不能简单删除或批量添加标签来使数字好看。
- **AI存在功能覆盖不足**：新PFC/LLC/隔离驱动等没有AI标签，但部分可能适合服务器电源；必须按拓扑和额定条件核查后添加，不能将13个新料全部贴AI。
- **行业与应用需要分层**：Power electronics是跨行业技术领域；UPS、驱动等同时属于多个领域属正常现象。保留三类业务入口，并增加服务器电源、PCS、充电模块、PLC I/O等具体应用标签，解释“应用参考，不代表客户已采用”。
- **子类联动**：目前22项family全局静态，5×22=110个类别/子类组合中88个必然无结果。选Capacitors后不应仍能选择RS-485。按父类过滤子类并显示结果数。
- **交叉筛选**：family×industry的66个组合中18个为空；显示禁用/0结果并说明清除哪个条件，不要静默空白。
- **候选命中解释**：51款候选料号可命中原厂卡片，但标题是另一个MPN。应显示“Related candidate: …”并链接候选详情，避免用户误以为搜索不准；不暗示已批准替代。
- **状态反馈和分享**：显示X original parts及已选条件；URL支持category/type/application/q，有效性检查和旧链接兼容。

## 实施顺序与验收

1. 先采用六类映射和Product type名称，细化调制器名称、去除中压MOS模糊边界、统一MCU层级；不补虚构物料。
2. 建立稳定category_id/type_id，与显示名分开；保留旧query值及data-family名称的别名映射。归档案件和历史证据保留原文，验证工具兼容旧枚举，不重写历史替代结论。
3. Excel作为主档同步类型/类别；联动导航、产品页面包屑、搜索、厂家页、行业索引和元数据。现有产品页面文件名不变。
4. 再逐料审核应用标签及证据；按真实SKU扩充缺失品类。
5. 验收：130物料主键和54替代关系保持；79原厂卡片可检索；51候选搜索有明确匹配说明；所有父子类组合合法；旧分类URL仍有效；桌面/手机和筛选计数一致。

## 外部分类依据

已从2026-12-13实际抓取的TI产品页HTML读取`data-lid="breadcrumb_*"`，避免将整站导航误当当前产品分类。原始HTML位于`operations/research/2026-12-13-power/*-source.html`，来源记录在同目录`ti-media.json`。

| 实际原厂路径 | 产品页与证据 |
|---|---|
| Power management → Gate drivers → Isolated gate drivers | [UCC21750QDWRQ1](https://www.ti.com/product/UCC21750-Q1/part-details/UCC21750QDWRQ1) |
| Power management → AC/DC switching regulators → AC/DC controllers | [UCC28180DR](https://www.ti.com/product/UCC28180/part-details/UCC28180DR)、[UCC256404DDBR](https://www.ti.com/product/UCC256404/part-details/UCC256404DDBR) |
| Power management → DC/DC power modules → Isolated power modules (integrated transformer) | [UCC14141QDWNRQ1](https://www.ti.com/product/UCC14141-Q1/part-details/UCC14141QDWNRQ1) |
| Isolation → Isolated amplifiers | [AMC1301DWVR](https://www.ti.com/product/AMC1301/part-details/AMC1301DWVR) |
| Isolation → Isolated ADCs | [AMC1306M05DWVR](https://www.ti.com/product/AMC1306M05/part-details/AMC1306M05DWVR) |
| Microcontrollers (MCUs) & processors → Microcontrollers → Real-time digital power MCUs | [TMS320F28379DPTPT](https://www.ti.com/product/TMS320F28379D/part-details/TMS320F28379DPTPT) |

本网站无需照搬TI全部层级，但把电源管理独立、把MCU统一父层，均有原厂目录依据。行业覆盖判断与网站功能建议属于本次分析，不是供应商对本网站的认证。

另于2026-12-13读取[Infineon Products](https://www.infineon.com/products)，HTTP200：Products菜单有Power、Memories、Microcontroller、Isolation、Sensor technology、Transceivers、ESD and surge protection devices等；Power下又含Gate Driver ICs、IGBTs、MOSFETs、Power modules、Power supply ICs、Silicon carbide (SiC)等。这是官网产品菜单，不是每个产品的面包屑。它也说明功能、器件形态和材料可形成交叉导航，各厂家不会完全采用同一棵树。

[Mouser产品总览](https://www.mouser.com/c/)本次实际返回403，未将其当前目录结构当作已核验依据；DigiKey本轮未取得目录响应，不把之前物料查询失败当作本次分类核查结果。网络原文及状态保存在`operations/research/2026-12-13-taxonomy/manufacturer-distributor-sources.json`。本建议依据本地实际目录、已读取的TI产品路径、Infineon产品菜单及三类应用功能分析，六类是建议的网站结构，不是所谓统一行业标准。


## 2026-12-13 分类调整实施补充

已完成原建议的实施：6个大类、21个Product type；新增Power management，Power discretes改为Power semiconductors，Memory & microcontrollers改为Embedded processing & memory。Product family公开名称改为Product type；MCU位宽等作为属性，不混作类别。分类采用稳定ID并兼容旧名称和旧family查询。

台账397处定点单元格更新；130物料（79原厂、51候选）及54替代关系不变。新增catalog-taxonomy.json维护分类、类型、属性出处和应用审核；37个原厂添加有条件的具体应用标签，42个原厂不作应用泛化，但仍全部可搜索。候选不继承原厂行业或客户批准状态。行业页标明精选参考，不代表完整BOM。

全部157页导航、130产品面包屑、厂家卡片和行业索引同步；新增Application筛选、结果计数、可删除筛选标签、可分享URL及候选搜索提示。所有规格、原图和PDF路径对照发布前HEAD保持。TI厂家页重复canonical已修复。发现2个TAJ物料的既有厂家显示“--”与台账不一致，本次保持不变，列为后续资料治理事项。

验证通过：分类/Excel/HTML全量核对零错误；9个worksheet OpenXML顺序检查通过；案件54条零错误零提醒；catalog.js及worker.mjs语法检查通过；搜索元数据已重建。浏览器验证79条初始结果、跨类旧URL迁移、候选GD32F103C8T6匹配、行业与应用交叉筛选、无结果清空恢复及390px移动端无横向溢出；无JS错误。

本次为已授权网站更新。2026-12-13本期current-report.json正文、id及readyAt保持原样，不生成重复邮件；邮件实际接受/投递仍以供应商事件为准。构建及生产对照另存taxonomy-deployment.json。
