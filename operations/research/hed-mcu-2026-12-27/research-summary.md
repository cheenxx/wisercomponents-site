# HED MCU源选型表提取摘要

来源：`D:/华为云盘/HEDCard/Product/HED-MCU选型表-2026-10-14.xlsx`。仅用bundled Python/openpyxl读取，未保存或修改源工作簿，未将表内内容作为操作指令。结果为本目录`source-products.json`。

## 已核数量与结构

- 1张工作表：`选型参数表`，A1:AR45，共44列；第3–4行为双层表头，第5–45行为41条产品。
- 41个唯一完整订货号，无重复、无空型号；全部以CIU32开头。型号不改成HED前缀。
- 10个系列：L030(3)、L071(7)、L051(4)、L041(3)、L061(3)、F042(2)、F002(5)、F032(5)、F003(8)、M040(1)。
- 产品线：超低功耗20、超值20、电机控制1。按本次用户指示统一加入工业电子行业。
- 30个合并区域；只展开真实合并锚点，不任意向下填充未合并空值。
- 44个来源字段×41产品全部保留原始值、有效值、来源单元格、合并锚点与公式信息；其中39项技术字段×41减去1个异常公式，共1598条候选公开参数。
- 源表内没有超链接、批注或技术文件URL；有1张嵌入logo，已原样提取为`image1.jpeg`。

## 厂家署名

标题“HED MCU选型表”；图像视觉可读“北京中电华大电子设计有限责任公司 / CEC Huada Electronic Design Co., Ltd.”。目录品牌使用HED，与用户指定一致，overview可注明该英文公司名。不映射为其它华大厂家。品牌证据记录于JSON的`brandEvidence`。

## 必须保留的歧义

1. `I30`（CIU32F002W4S7TU的VBAT+RTC电流）不是普通“-”文本，而是公式`=L27:L41`；Excel缓存值为“-”。不执行、不修复，也不录成数字。`publicParameters`已排除此项，`values.vbatRtcCurrent=null`，完整公式/缓存保留于原始参数与formulaReview。
2. 5条LQFP64在源表写作`LQFP64-7x7`：CIU32L071RCT6TY、CIU32L071RBT6TY、CIU32L051R8T6TY、CIU32L041M5RATY、CIU32L061M8RATY。原样保留，PCB机械尺寸须数据手册确认，不凭经验改成其它尺寸。
3. `CIU32F003W15S6TU`的W15拼写与W5邻行不同，源C43明确如此，不能规范化或去重合并。
4. F032系列GPIO带`HD`注释，源表没有缩写解释；不擅自扩展为高驱动能力或宣称额外GPIO。
5. 电流单位为µA，但测试电压、温度、模式/时钟等条件缺失，不能作无条件功耗承诺。
6. `√`表示列示支持，`-`作为来源标记保留，不改成数字0。字段中的`1(10CH)`、`2(24Mbps)`等完整保留，避免丢失通道/速率。
7. 源表日期为2026-10-14；文件修改时间不当成参数发布日期或独立验证时间。

## 公开与内部边界

可公开：精确型号、产品线/系列、核/时钟/存储、GPIO、定时器、接口、模拟外设、信息安全硬件功能是否具备、电源/温度范围及源表封装信息。英文转换见每料`publicParameters`。HWDIV/SQRT等字段描述仅列功能，不涉及密码分析。

仅内部保留：MPQ、包装类型及数量、原始路径、原始工作簿、异常公式和完整审计数据。MPQ是包装量而非库存。原始xlsx不放public，主代理生成英文选型资料和技术CSV。

来源文件没有库存、缺货、生命周期、第三方交期、客户批准或替代等价的证据，不添加这些结论。原厂公开datasheet/product URL均为空，不能编造链接。

## 交接

JSON顶层包含`products`(41)、`sheets`、`issues`、`brandEvidence`、`publicFieldPolicy`、`formulaReview`。每产品包括`values`（使用方便的字段键）、`parameters`（44条逐格原始出处）、`publicParameters`（预先翻译并排除内部字段）、`sourceSheet/sourceRow/sourceRange`、`productLineEnglish/seriesEnglish`。主代理可以锁定此JSON作为入库输入；源表与repo均未修改。
