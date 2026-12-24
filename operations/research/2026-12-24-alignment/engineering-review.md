# 2026-12-24 网站对齐工程审核

范围：只读核对已有 MCU 候选关系与本地原厂数据手册，审查行业映射边界。未搜索新增替代料，未作客户应用批准，未编辑网站或主档。下列页码采用手册印刷页码；括号内为 PDF 文件页序。

## 必须修正的既有参数

**GD32F103RBT6 SRAM 应为 20 KB，不是现有网站和 taxonomy 的 64 KB。**

- 现有 `public/documents/C77963.pdf` 与 `C77994.pdf` 均为 GigaDevice GD32F103xx Datasheet Rev 3.1, Dec. 2024。
- 印刷 p8（PDF p9）Table 2-1：RB 列 Flash 128 KB、SRAM 20 KB。
- 应同步检查 `candidate-gigadevice-gd32f103rbt6.html`、`original-stmicroelectronics-stm32f103rbt6.html` 的关系比较表、catalog.xlsx 的参数行、catalog-taxonomy.json 的 ramSize、components.html 搜索属性及 Product JSON-LD。不应改写其它 GD32 型号的 RAM。
- 公开依据：[GD32F103 数据手册现有副本](https://wisercomponents.com/documents/C77963.pdf#page=9)。

## 可用于透明比较表的 C8T6 参数

| 项目 | STM32F103C8T6 | GD32F103C8T6 | APM32F103C8T6 |
|---|---|---|---|
| 原厂 | STMicroelectronics | GigaDevice | Geehy |
| CPU | Cortex-M3 | Cortex-M3 | Cortex-M3 |
| 最高主频 | 72 MHz | 108 MHz | 96 MHz |
| Flash / SRAM | 64 KB / 20 KB | 64 KB / 20 KB | 64 KB / 20 KB |
| VDD 工作范围 | 2.0–3.6 V | **2.6–3.6 V** | 2.0–3.6 V |
| 封装本体 / 脚距 | LQFP48, 7 × 7 mm / 0.5 mm | LQFP48, 7 × 7 mm / 0.5 mm | LQFP48, 7 × 7 mm / 0.5 mm |
| T6 环境温度范围 | −40 to +85 °C | −40 to +85 °C | −40 to +85 °C |
| 状态 | 比较基准 | 待应用验证候选 | 待应用验证候选 |

证据：

- ST DS5319 Rev 18, March 2022：p1 / p10 功能参数；p26 LQFP48 引脚；p101–102 封装及焊盘；p107 订货号和温度代码。[C8734.pdf](https://wisercomponents.com/documents/C8734.pdf)。
- GigaDevice GD32F103xx Rev 3.1, Dec. 2024：p7–8（PDF p8–9）CPU、Flash/SRAM；p58（PDF p59）Table 4-2 VDD 2.6–3.6 V；p43–45（PDF p44–46）LQFP48 引脚；p101–102（PDF p102–103）封装/焊盘；p108（PDF p109）C8T6 订货温度。[C77994.pdf](https://wisercomponents.com/documents/C77994.pdf)。
- Geehy APM32F103x4x6x8 V1.4, June 2025（修订记录印刷 p53 / PDF p54）：p1、p5（PDF p2、p6）CPU/内存/供电；p7–11（PDF p8–12）引脚；p43–44（PDF p44–45）尺寸/焊盘；p51（PDF p52）完整订货号温度。[C393540.pdf](https://wisercomponents.com/documents/C393540.pdf)。

## 需要明确写出的差异和待测项目

1. **引脚功能不是只看封装名。** GD32 Rev 3.1 p43 的 pin 5/6 仅列 OSCIN/OSCOUT；p109（PDF p110）修订记录 Rev 2.11 删除小封装 OSC 的 PD0/PD1 remap 描述。ST p26 标 PD0-OSC_IN / PD1-OSC_OUT；Geehy p11 注释明确复位为 OSC，可软件改 PD0/PD1。使用这两个引脚作 GPIO 的旧板不能据“LQFP48 相同”判断兼容。
2. **供电下限不同。** GD32 2.6 V 下限高于另外两款 2.0 V；低电压运行、上电斜率、欠压复位、RTC 备份、掉电保持均需复核。
3. **机械容差不同。** ST p101 D1/E1 6.8–7.2 mm；GD32 p101 为 6.9–7.1 mm；Geehy p43 为 7.00 ±0.10 mm。三者名义尺寸相同不等于每项机械数据一致。ST/GD 推荐焊盘图相近，但仍需对照实际PCB和装配工艺。
4. **热参数不能直接互换。** ST p104 LQFP48 θJA=55 °C/W；GD32 p105（PDF p106）θJA=64.40 °C/W，注明自然对流2S2P板，模拟值符合JEDEC。不同测试板和方法不能据此作一方“更凉”结论；目标频率、电源、I/O负载须测功耗和温升。Geehy本次未取得可直接同比的θJA表，不补猜值。
5. **动态/软件差异待板级测试。** 主频、时钟树、Flash等待/擦写时序、ADC采样和校准、复位/启动、USB/CAN、定时器、DMA、低功耗唤醒、编程工具、固件库和勘误须逐项复核。本次没有运行客户固件，也没有客户BOM、环境或批准记录。
6. **资格边界。** T6工业温度不等于AEC-Q、功能安全或继电保护系统认证；本次未确认任何上述整机资格。公开称“候选，需重新验证”，不能称pin-to-pin、drop-in或客户已批准。

## 130行行业映射处理规则

- 附件评分是子类相关性，不能直接改成客户采用、系统适用性或shortage=true。主档可以补全“选型/询盘范围”标签，但需另存依据和应用限制；原有 applicationReview 的细分判断要保留历史。
- **所有低压 MLCC / 钽 / 聚合物电容必须指向具体低压辅助电源轨。** 16/25/35 V 不能直接放48/54 V母线；50 V MLCC也不能放54 V母线。额定值之外还要核 DC bias 后有效容值、温度、降额、浪涌/纹波。不要把“高容”翻成AI-grade。
- 钽电容的MnO2和聚合物体系不得当作同一ESR/浪涌行为。现有T491/TAJ不能因为评分3就描述成服务器核心供电电容。可称“auxiliary rail filtering, subject to derating and surge review”。
- 40 V BSC010N04LSI 只可在满足峰值VDS限制的低压同步整流等节点；不能直接48V。现有taxonomy已明确这一点，保留。
- LM2596 为控制板辅助降压，输入范围与峰值须核查，不能据“DC/DC”标签用于48/54 V输入。
- UCC14141为隔离栅极偏置电源，不是门极信号驱动器；UCC21750才是隔离门驱。AI链标签只能表示适合条件评估的隔离功率段，不能宣称服务器BOM已采用。
- C3M0030090K / IMW120R045M1XKSA1 保留lifecycle/legacy标签，不重新放入“新设计推荐/紧缺现货”产品池。型号停产不代表全球缺货或无库存。
- MCU、RS-485、TVS、NOR 可映射工业控制/保护计量控制板功能；它们不直接证明计量精度、隔离等级、浪涌认证或保护继电器功能安全。
- LED 页面区分 AC/DC 前级与低压恒流驱动；buck LED driver 不等于隔离市电驱动。初级开关/整流与TVS保护也不是一套完整安全认证LED电源BOM。
- 不批量赋予 automotive。原有两款Q1也须按具体型号文档和应用资格核查；其它工业料不能因通用可用性评分变成车规料。
- 目前未获得任何新增候选的客户应用批准；本次无需新增替代关系。

## 建议公开比较表简短文案

“These are engineering comparison candidates, not approved replacements. Supply range, oscillator-pin behavior and maximum clock rate differ. Review the manufacturer datasheets and qualify firmware, peripherals and the target PCB before substitution.”

网页应链接现有手册并显示版本/页码。上述审核为目录事实核对，不是完整替代验证报告。
