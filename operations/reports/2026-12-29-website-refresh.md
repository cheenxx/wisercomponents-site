# 网站页面设计更新 · 2026-12-29

本次为用户指定的网站设计专项，非双周物料调查。基线：origin/main 6e48520。使用独立工作树制作，原工作区已有未提交修改保持原状。

## 变更

- About 参考 https://aichiplink.com/about-us 的大图首屏、交错图文与四项优势布局，结合用户提供的《首栏about.txt》，整理英文文案，加入 Discuss a BOM item 按钮；Our team 原文保留。
- Our industry partners 原有31张卡片完整迁至 Manufacturers，两页20+11，桌面4列；保留卡片样式。没有复制 ROHM 独立链接或 Our team。全站主导航新增 Manufacturers，旧站内 about.html#partners 链接迁移。
- 首页 Start with your component gap 改为8张带元器件代表图的整卡链接，无下划线。原页面实际7个入口，补入已有 HED MCU 专题作为第8个入口。
- Explore by industry 保留行业主卡片，去除下方类别链接和说明；Component supply watch 整块删除；Alternative Asian Brands 保留。
- 刷新搜索摘要、canonical 和 sitemap；不修改料号、电气参数、产品主图数据、替代关系、工作簿、询价服务和既有固定周期邮件。

## 图片

新增两张 Unsplash 场景配图，非本公司实际办公地点或设施的证明：

- 电路板：https://images.unsplash.com/photo-1518770660439-4636190af475?auto=format&fit=crop&w=1600&q=85
- 办公场景：https://images.unsplash.com/photo-1497366811353-6870744d04b2?auto=format&fit=crop&w=1200&q=85
- 使用许可：https://unsplash.com/license

其余 About 图片复用现有网站供应链、电子检测场景；首页卡片图片复用现有元器件资料，HED 图片仍明确为封装图，非产品照片。

## 验收

- 发布审核代理只读核对通过：31张厂家卡片逐字保留、20+11分页、全站导航、所有本地href/src均存在、无operations私有路径外泄。
- 桌面厂家4列、手机390px无横向溢出；About和首页卡片已浏览器视觉检查。8个卡片链接均无下划线，图片载入成功。
- 厂家分页点击通过；STM32F103 搜索返回2条原厂产品。
- 原工作区 `node operations/tools/ops.mjs validate`：0错误，55条既有案件/租约过期提醒；远程基线不包含此本地工具，因此从原工作区执行。
- `node --check worker.mjs` 通过；`operations/search_metadata.py` 重建227页、184个产品元数据。
- 本次不新增报告邮件，不刷新或重发既有固定周期正文。

发布提交、构建与生产核对另存 `2026-12-29-website-refresh-deployment.json`。
