# 2026-12-24 客户页面文案整改

用户指出公开页出现内部研究引用。将供应观察页改为客户采购入口，删除行业报告出处、核查日期、短缺证据判断及产品证据页码等审核文案。保留产品参数、具体电压/封装/固件限制和原厂资料链接。

本次不修改物料参数、替代关系、库存或已部署的同期期报邮件正文。旧文案归档在 operations/research/2026-12-24-alignment/customer-copy/internal-copy-archive.json。构建脚本增加客户文案处理层，避免重新生成时回退。

修改页面：
- public/about.html
- public/collection-high-capacitance-mlcc.html
- public/collection-power-control.html
- public/collection-power-semiconductors.html
- public/collection-stm32f103.html
- public/collection-tantalum.html
- public/index.html
- public/industry-ai.html
- public/industry-energy.html
- public/industry-industrial.html
- public/industry-lighting.html
- public/industry-metering.html
- public/manufacturer-kyocera-avx.html
- public/manufacturer-texas-instruments.html
- public/manufacturer-winbond.html
- public/original-kyocera-avx-12105c106mat2a.html
- public/original-kyocera-avx-22201c226mat2a.html
- public/original-kyocera-avx-tcjd107m025r0040e.html
- public/original-texas-instruments-ads131m04ipwr.html
- public/original-texas-instruments-ina240a1pwr.html
- public/original-texas-instruments-lm5069mm-2-nopb.html
- public/original-texas-instruments-tps92512dgqr.html
- public/original-texas-instruments-ucc28070pwr.html
- public/original-texas-instruments-ucc28740d.html
- public/original-winbond-w25q256jveiq.html
- public/original-winbond-w25q256jvfiq.html
- public/original-wolfspeed-c3m0075120k.html
- public/shortage-watch.html
