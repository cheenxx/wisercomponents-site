# 2026-12-27 全网供应筛选

## 最终升级（2026-12-27 03:17 UTC）

工程发现Murata公开PIM产品搜索后，研究侧独立重取三颗完整L后缀订货号，逐条验证`partNumWithPackageCode`精确包含目标型号、`productionStatus=plannedDiscontinue`、`productionEndDate=20270930`。已将GRM32MR71H474KA01L、GRM32MR72A474KA01L、GRM32NC81C226ME15L从渠道推断升级为`confirmed-lifecycle-risk`，并加`lifecycleStatus=planned-discontinuation`。最终为**5项原厂生命周期风险（2项已停产/obsolete，3项计划停产）、2项有限渠道推断、15项不列优先**。计划生产结束日为2027-09-30，不能叫最后下单或最后交付日，也不能说目前已停产。

原始响应、POST请求参数及抓取时间位于`murata-lifecycle-evidence.json`与三份`murata-MPN.json`；`screened-candidates.json`已更新英文公开文案及来源，并完整保留库存反证。原厂推荐替代字段带`#`包装占位，不当成已确认完整订货号或直接替代。下文记录初筛过程，以上最终升级优先。

本班实际筛选22个既有目录原厂料号，先尝试Farnell/TME/Arrow/RS的88次直连，再补Newark/Avnet/Rochester及聚合页面。原厂公开型号页面9次均有可读内容。Findchips与Octopart的44次查询返回可读型号/渠道记录，扭转上一班仅有403的证据不足状态。可落站候选及反证逐项见 `screened-candidates.json`。

## 透明分级

- A / confirmed-lifecycle-risk：原厂明确停产状态，仅证明生命周期风险，不代表所有渠道无货。
- B / inferred-supply-pressure：精确订货号在选定主流渠道公开聚合中显示有限供应，可推断需优先询价/二源验证，不能声称全球短缺已证实。不同聚合商可能使用相同数据流，不能把它们当完全独立库存调查；重复渠道不相加。
- C / not-priority：多个主流渠道公开报货或证据不足，不进入紧缺优先名单。没有客户订单规模，无法把库存直接转换成供需缺口。

## 7个优先线索

1. C3M0030090K：Wolfspeed原厂本期仍为Obsolete，原厂后继C3M0032120K/C4MS036120K；选定聚合授权渠道库存有限，独立渠道报货仍需追溯。最适合公开为遗留BOM迁移事项。
2. IMW120R045M1XKSA1：Infineon原厂精确OPN discontinued；原厂后继IMW120R040M1H。多渠道仍报余量，不能写当前断供，但长期生产迁移有依据。
3. BSC010N04LSI：原厂完整订货号为BSC010N04LSIATMA1，Active and preferred；选定主流库存聚合偏低。不要把基本型号与订货后缀混淆。
4. GRM32MR71H474KA01L：TTI/Avnet/Arrow聚合为0，但Findchips另有TME20，须保留反证，有限渠道偏紧推断。
5. GRM32MR72A474KA01L：TTI/Avnet/Arrow/TTI Europe聚合为0，独立商报货；有限渠道偏紧推断。
6. GRM32NC81C226ME15L：两家主流聚合0，独立商报货；Findchips无精确命中，其类似型号不得当同料证据。仅低优先供货观察。
7. C3216X5R1V226MTJ00E：TTI Asia显示Contact，其他报货多为独立渠道；不能把未给数量当零库存。仅授权渠道可见性较低的观察项，Maritex -U1后缀需另核包装。

上述亚洲候选与可替代性由工程代理审核；研究侧未对候选作drop-in或客户批准结论。

## 15个未列优先

C3D10065A、GRM32CR72A105KA35L、GRM32NC81C226KE15L、GRM55ER72A475KA01L、LM2596S-5.0/NOPB、LM2596S-ADJ/NOPB、MAX485ESA+T、OPA335AIDBVR、STM32F103C8T6、STM32F103RBT6、STM32F407VGT6、TAJB226K016RNJ、TAJD476K025RNJ、SMBJ24A-13-F、SMCJ33A-13-F均有多个渠道公开报货反证。不能套用高端MLCC、MCU或电源品类压力泛称本料紧缺。

## 数据使用限制

- 公共页面只使用screened-candidates.json的publicSupplyText及原厂工程事实，不刊内部库存数量、价格或第三方交期。
- 聚合返回的币种为网站估算显示，没有地区/数量/包装/税费一致的可比采购报价，不能计算实际价差。
- 聚合搜索有同名异厂与错误技术描述：LM2596S-ADJ/NOPB首个Octopart结果为非TI同名厂，已只采Findchips的TI精确结果；STM32F103C8T6的聚合描述错误写Cortex M4，技术字段不能取它。
- Avnet直连返回HTTP200但静态页面缺库存内容；Rochester所试搜索路径404不能解释为无上架。
- Fusion（2026-12-22）与Sourceability（2026-10-14）本期再次HTTP200，支持选择性品类压力背景，不支持全球MPN排名；不用其风险分值代替型号级核查。
- 原厂EOL页未拿到完整PDN编号/LTB/LTS，不编造截止日期。

研究只写当前work目录；未改catalog、公开网站、提交或发信状态。
