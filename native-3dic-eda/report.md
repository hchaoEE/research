# native 3DIC EDA 调研报告

> 共调研 13 个工具/平台

## 目录

1. [AMD Xilinx 3D-IC Tools](#amd-xilinx-3d-ic-tools) - **AMD (原Xilinx)** | 2020 | 2.5D/3D | 3D FPGA设计、异构集成
2. [Ansys RedHawk-SC Electrothermal](#ansys-redhawk-sc-electrothermal) - **Ansys** | 2021 | 2.5D/3D/Chiplet | 高性能计算热管理、AI芯片热设计、移动处理器热优化、HBM热分析
3. [ASE SPI 3D Design Kit](#ase-spi-3d-design-kit) - **ASE Group / SPI** | 2019 | 2.5D/3D/Chiplet | 3D封装设计、扇出封装、系统级封装
4. [Cadence Integrity 3D-IC](#cadence-integrity-3d-ic) - **Cadence Design Systems** | 2021 | 2.5D/3D/Chiplet | HBM集成、Logic-on-Logic、传感器集成、射频模块
5. [Intel EMIB Foveros Tools](#intel-emib-foveros-tools) - **Intel** | 2018 | 2.5D/3D | Intel处理器、AI加速器、数据中心芯片
6. [Keysight PathWave ADS](#keysight-pathwave-ads) - **Keysight Technologies** | 2020 | 2.5D/3D | 高频3D-IC、射频模块、高速SerDes、毫米波芯片
7. [Micron HBM Ecosystem](#micron-hbm-ecosystem) - **Micron Technology** | 2016 | 3D | HBM存储集成、AI加速器、GPU
8. [Samsung 3D-IC PDK](#samsung-3d-ic-pdk) - **Samsung Electronics** | 2020 | 2.5D/3D/Chiplet | 移动处理器、AI芯片、HBM集成
9. [Siemens Calibre 3DSTACK](#siemens-calibre-3dstack) - **Siemens EDA** | 2020 | 2.5D/3D/Chiplet | 3D-IC物理验证、多芯片封装验证、Chiplet集成验证
10. [Synopsys 3DIC Compiler](#synopsys-3dic-compiler) - **Synopsys** | 2021 | 2.5D/3D/Chiplet | HBM集成、高性能计算、AI加速器、移动处理器
11. [TSMC 3DFabric](#tsmc-3dfabric) - **TSMC** | 2020 | 2.5D/3D/Chiplet | 高性能计算、AI加速器、移动SoC
12. [UCIe Consortium Tools](#ucie-consortium-tools) - **UCIe Consortium** | 2022 | Chiplet | Chiplet互连标准化
13. [Zuken CR-8000](#zuken-cr-8000) - **Zuken** | 2018 | 2.5D/3D | 芯片-封装-PCB协同设计、系统级封装

## AMD Xilinx 3D-IC Tools

### 基本信息

**vendor**: AMD (原Xilinx)

**release_year**: 2020

**license_model**: 随器件授权

**integration_type**: 2.5D/3D

### 技术特性

**tsv_support**: SSI器件TSV设计支持

**thermal_analysis**: 器件级热分析工具

**signal_integrity**: 3D FPGA互连信号完整性分析

**power_delivery**: 电源完整性分析

**die_stacking_config**: 支持AMD Stacked Silicon Interconnect技术

**target_applications**: 3D FPGA设计、异构集成

### 应用场景

**foundry_support**: 台积电专用工艺

**chiplet_support**: AMD Chiplet架构支持

**pdk_availability**: AMD专用PDK

### 生态系统

**workflow_integration**: 与Vivado设计套件集成

**user_base**: FPGA设计师

**market_position**: FPGA领域3D集成的专用工具

### 其他信息

**tool_name**: AMD Xilinx 3D-IC Tools

### 不确定字段

以下字段信息尚不确定：

- latest_version
- physical_verification
- bump_pitch_support
- hybrid_bonding
- multi_physical_domain
- cost_analysis
- cloud_support

---

## Ansys RedHawk-SC Electrothermal

### 基本信息

**vendor**: Ansys

**release_year**: 2021

**license_model**: 订阅制/永久授权

**integration_type**: 2.5D/3D/Chiplet

### 技术特性

**tsv_support**: TSV热特性建模和电热耦合分析

**thermal_analysis**: 业界领先的3D-IC热分析平台，支持全芯片热分布、热点识别和热管理设计

**signal_integrity**: 支持电热耦合对信号完整性的影响分析

**power_delivery**: 电源完整性分析和电源网络压降分析，支持3D电源分布

**die_stacking_config**: 支持各种堆叠配置的热建模和分析

**bump_pitch_support**: 支持精细间距结构的热分析

**hybrid_bonding**: 支持混合键合界面热特性分析

**multi_physical_domain**: 核心能力为多物理场协同仿真，集成电热机械应力分析

**target_applications**: 高性能计算热管理、AI芯片热设计、移动处理器热优化、HBM热分析

### 应用场景

**foundry_support**: 主流代工厂工艺热模型支持

**chiplet_support**: 支持Chiplet架构热建模和多芯片热耦合分析

**pdk_availability**: 热特性PDK支持

### 生态系统

**workflow_integration**: 与Cadence、Synopsys等主流EDA工具集成

**cloud_support**: 支持Ansys Cloud部署

**market_position**: 3D-IC电热分析领域领先工具，广泛用于高性能3D-IC设计

### 其他信息

**tool_name**: Ansys RedHawk-SC Electrothermal

### 不确定字段

以下字段信息尚不确定：

- latest_version
- physical_verification
- cost_analysis
- user_base

---

## ASE SPI 3D Design Kit

### 基本信息

**vendor**: ASE Group / SPI

**release_year**: 2019

**license_model**: OSAT服务

**integration_type**: 2.5D/3D/Chiplet

### 技术特性

**tsv_support**: OSAT TSV设计规范

**thermal_analysis**: 封装级热分析支持

**signal_integrity**: 封装互连信号完整性

**power_delivery**: 封装电源完整性

**physical_verification**: OSAT DRC规则

**die_stacking_config**: 支持多种OSAT堆叠配置

**bump_pitch_support**: 支持OSAT bump能力范围

**hybrid_bonding**: 部分OSAT支持混合键合

**multi_physical_domain**: 封装级多物理场分析

**target_applications**: 3D封装设计、扇出封装、系统级封装

### 应用场景

**foundry_support**: 多代工厂兼容

**chiplet_support**: Chiplet封装集成

**cost_analysis**: 提供封装成本估算

**pdk_availability**: OSAT PDK和设计规则

### 生态系统

**workflow_integration**: 与芯片设计工具集成

**user_base**: OSAT客户

**market_position**: OSAT 3D封装的重要工具

### 其他信息

**tool_name**: ASE SPI 3D Design Kit

### 不确定字段

以下字段信息尚不确定：

- latest_version
- cloud_support

---

## Cadence Integrity 3D-IC

### 基本信息

**vendor**: Cadence Design Systems

**release_year**: 2021

**license_model**: 订阅制/永久授权

**integration_type**: 2.5D/3D/Chiplet

### 技术特性

**tsv_support**: 完整TSV建模、规划和优化，支持硅通孔全流程设计

**thermal_analysis**: 集成热分析引擎，支持3D-IC热分布仿真和热点检测

**signal_integrity**: 支持3D互连信号完整性分析，含寄生参数提取

**power_delivery**: 电源传输网络分析和电源完整性验证

**physical_verification**: 集成DRC/LVS验证，支持多芯片堆叠物理验证

**die_stacking_config**: 支持face-to-face、face-to-back等多种堆叠配置

**bump_pitch_support**: 支持40μm及以下bump pitch

**hybrid_bonding**: 支持混合键合(Hybrid Bonding)技术

**multi_physical_domain**: 支持电热协同仿真、机械应力分析等多物理场仿真

**target_applications**: HBM集成、Logic-on-Logic、传感器集成、射频模块

### 应用场景

**foundry_support**: TSMC、Samsung、Intel等主流代工厂工艺节点支持

**chiplet_support**: 支持UCIe标准，支持多种Chiplet互连架构

**pdk_availability**: 主流代工厂PDK完整支持，含3D封装专用设计套件

### 生态系统

**workflow_integration**: 与Virtuoso、Genus、Innovus等Cadence工具链深度集成

**cloud_support**: 支持Cadence Cloud部署

**market_position**: 业界领先的统一3D-IC设计平台，提供从架构到实现的完整解决方案

### 其他信息

**tool_name**: Cadence Integrity 3D-IC

### 不确定字段

以下字段信息尚不确定：

- latest_version
- cost_analysis
- user_base

---

## Intel EMIB Foveros Tools

### 基本信息

**vendor**: Intel

**release_year**: 2018

**license_model**: 内部使用/合作伙伴授权

**integration_type**: 2.5D/3D

### 技术特性

**tsv_support**: Foveros TSV技术支持

**thermal_analysis**: Intel内部热分析工具链

**signal_integrity**: EMIB互连信号完整性分析

**power_delivery**: 电源完整性分析

**physical_verification**: Intel内部验证流程

**die_stacking_config**: 支持EMIB 2.5D和Foveros 3D堆叠

**bump_pitch_support**: 支持55μm EMIB和36μm Foveros间距

**hybrid_bonding**: Foveros Direct支持混合键合

**multi_physical_domain**: 内部多物理场分析能力

**target_applications**: Intel处理器、AI加速器、数据中心芯片

### 应用场景

**foundry_support**: Intel代工服务(IFS)支持

**chiplet_support**: Intel Chiplet架构标准

**pdk_availability**: Intel内部PDK

### 生态系统

**workflow_integration**: Intel内部设计流程

**user_base**: Intel内部及IFS客户

**market_position**: Intel自有先进封装技术的专用工具链

### 其他信息

**tool_name**: Intel EMIB Foveros Tools

### 不确定字段

以下字段信息尚不确定：

- latest_version
- cost_analysis
- cloud_support

---

## Keysight PathWave ADS

### 基本信息

**vendor**: Keysight Technologies

**release_year**: 2020

**license_model**: 订阅制/永久授权

**integration_type**: 2.5D/3D

### 技术特性

**tsv_support**: TSV电磁特性建模

**signal_integrity**: 业界领先的3D互连高频电磁仿真，支持信号完整性分析

**power_delivery**: 电源完整性高频分析

**die_stacking_config**: 支持3D堆叠互连结构电磁建模

**bump_pitch_support**: 支持高频微凸点建模

**hybrid_bonding**: 支持混合键合高频特性分析

**multi_physical_domain**: 电磁-热协同分析能力

**target_applications**: 高频3D-IC、射频模块、高速SerDes、毫米波芯片

### 应用场景

**foundry_support**: 主要代工厂高频模型支持

**chiplet_support**: 支持Chiplet高频互连建模

**pdk_availability**: 高频工艺PDK支持

### 生态系统

**workflow_integration**: 与主流RFIC设计工具集成

**cloud_support**: 支持云端部署

**market_position**: RF/毫米波3D-IC电磁仿真的首选工具

### 其他信息

**tool_name**: Keysight PathWave ADS

### 不确定字段

以下字段信息尚不确定：

- latest_version
- thermal_analysis
- physical_verification
- cost_analysis
- user_base

---

## Micron HBM Ecosystem

### 基本信息

**vendor**: Micron Technology

**release_year**: 2016

**license_model**: 生态系统合作

**integration_type**: 3D

### 技术特性

**tsv_support**: HBM TSV设计规范和模型

**thermal_analysis**: HBM热特性模型

**signal_integrity**: HBM信号完整性规范

**power_delivery**: HBM电源完整性指南

**die_stacking_config**: HBM标准堆叠配置

**bump_pitch_support**: HBM标准bump间距

**multi_physical_domain**: HBM多物理场特性

**target_applications**: HBM存储集成、AI加速器、GPU

### 应用场景

**foundry_support**: 与代工厂合作支持

**chiplet_support**: 支持HBM作为Chiplet

**pdk_availability**: HBM设计指南和模型

### 生态系统

**workflow_integration**: 与SoC设计流程集成

**user_base**: HBM系统集成商

**market_position**: HBM生态系统的重要组成

### 其他信息

**tool_name**: Micron HBM Ecosystem

### 不确定字段

以下字段信息尚不确定：

- latest_version
- physical_verification
- hybrid_bonding
- cost_analysis
- cloud_support

---

## Samsung 3D-IC PDK

### 基本信息

**vendor**: Samsung Electronics

**release_year**: 2020

**license_model**: 代工厂PDK授权

**integration_type**: 2.5D/3D/Chiplet

### 技术特性

**tsv_support**: 三星TSV工艺PDK支持

**thermal_analysis**: 热分析模型和规则

**signal_integrity**: 互连信号完整性模型

**power_delivery**: 电源完整性设计规则

**physical_verification**: 三星DRC/LVS规则集

**die_stacking_config**: 支持I-Cube和H-Cube堆叠配置

**bump_pitch_support**: 支持40μm及以下bump pitch

**hybrid_bonding**: 支持X-Cube混合键合技术

**multi_physical_domain**: 多物理场模型支持

**target_applications**: 移动处理器、AI芯片、HBM集成

### 应用场景

**foundry_support**: 三星专属工艺节点

**chiplet_support**: 三星MDI(Multi-Die Integration)支持

**pdk_availability**: 三星代工厂PDK

### 生态系统

**workflow_integration**: 与主流EDA工具兼容

**cloud_support**: Samsung Cloud支持

**user_base**: 三星代工客户

**market_position**: 三星先进封装生态的核心PDK

### 其他信息

**tool_name**: Samsung 3D-IC PDK

### 不确定字段

以下字段信息尚不确定：

- latest_version
- cost_analysis

---

## Siemens Calibre 3DSTACK

### 基本信息

**vendor**: Siemens EDA

**release_year**: 2020

**license_model**: 订阅制/永久授权

**integration_type**: 2.5D/3D/Chiplet

### 技术特性

**tsv_support**: TSV DRC验证和TSV感知LVS检查

**physical_verification**: 业界标准的3D-IC物理验证平台，支持多芯片堆叠DRC/LVS/xLVS

**die_stacking_config**: 支持各种3D堆叠配置的物理验证

**bump_pitch_support**: 支持先进封装bump间距验证

**hybrid_bonding**: 支持混合键合结构的DRC和LVS验证

**target_applications**: 3D-IC物理验证、多芯片封装验证、Chiplet集成验证

### 应用场景

**foundry_support**: 所有主流代工厂和OSAT的3D工艺规则支持

**chiplet_support**: 支持Chiplet集成验证，支持UCIe物理层验证

**pdk_availability**: 全代工厂PDK验证规则支持

### 生态系统

**workflow_integration**: 与主要物理设计工具集成，支持行业标准格式

**cloud_support**: 支持云端部署

**market_position**: 3D-IC物理验证领域的市场领导者，几乎所有3D-IC设计都使用Calibre验证

### 其他信息

**tool_name**: Siemens Calibre 3DSTACK

### 不确定字段

以下字段信息尚不确定：

- latest_version
- thermal_analysis
- signal_integrity
- power_delivery
- multi_physical_domain
- cost_analysis
- user_base

---

## Synopsys 3DIC Compiler

### 基本信息

**vendor**: Synopsys

**release_year**: 2021

**license_model**: 订阅制/永久授权

**integration_type**: 2.5D/3D/Chiplet

### 技术特性

**tsv_support**: 支持TSV规划、布线和优化，集成TSV物理模型

**thermal_analysis**: 集成热分析工具，支持3D堆叠热管理设计

**signal_integrity**: 支持3D互连信号完整性分析和时序验证

**power_delivery**: 电源完整性分析和电源网络优化

**physical_verification**: 集成IC Validator支持3D-IC DRC/LVS验证

**die_stacking_config**: 支持多种堆叠配置含face-to-face和face-to-back

**bump_pitch_support**: 支持40μm及以下micro-bump pitch

**hybrid_bonding**: 支持铜-铜混合键合技术

**multi_physical_domain**: 支持多物理场协同仿真，含热、电、机械应力

**target_applications**: HBM集成、高性能计算、AI加速器、移动处理器

### 应用场景

**foundry_support**: TSMC、Samsung、Intel Foundry等主流工艺支持

**chiplet_support**: 支持UCIe标准，支持Chiplet架构设计和验证

**pdk_availability**: 主流代工厂PDK完整支持

### 生态系统

**workflow_integration**: 与Fusion Compiler、PrimeTime等Synopsys工具链集成

**cloud_support**: 支持Synopsys Cloud和混合云部署

**market_position**: Synopsys统一3D-IC解决方案，深度集成Fusion Compiler生态

### 其他信息

**tool_name**: Synopsys 3DIC Compiler

### 不确定字段

以下字段信息尚不确定：

- latest_version
- cost_analysis
- user_base

---

## TSMC 3DFabric

### 基本信息

**vendor**: TSMC

**release_year**: 2020

**license_model**: 代工厂服务

**integration_type**: 2.5D/3D/Chiplet

### 技术特性

**tsv_support**: TSMC-SoIC TSV技术支持

**thermal_analysis**: 热分析设计指南

**signal_integrity**: 信号完整性设计规则

**power_delivery**: 电源完整性设计指南

**physical_verification**: TSMC DRC/LVS规则

**die_stacking_config**: 支持SoIC、CoWoS、InFO多种堆叠配置

**bump_pitch_support**: 支持9μm间距微凸点(SoIC)

**hybrid_bonding**: SoIC支持混合键合

**multi_physical_domain**: 多物理场设计指南

**target_applications**: 高性能计算、AI加速器、移动SoC

### 应用场景

**foundry_support**: TSMC专属工艺

**chiplet_support**: 3Dblox标准支持

**pdk_availability**: TSMC OIP 3DFabric PDK

### 生态系统

**workflow_integration**: 与所有主流EDA工具集成

**cloud_support**: TSMC Cloud支持

**user_base**: TSMC代工客户

**market_position**: 业界最先进的代工3D封装平台，3DFabric生态核心

### 其他信息

**tool_name**: TSMC 3DFabric

### 不确定字段

以下字段信息尚不确定：

- latest_version
- cost_analysis

---

## UCIe Consortium Tools

### 基本信息

**vendor**: UCIe Consortium

**release_year**: 2022

**license_model**: 开放标准

**integration_type**: Chiplet

### 技术特性

**signal_integrity**: UCIe物理层信号完整性规范

**physical_verification**: UCIe物理层验证指南

**die_stacking_config**: 支持UCIe多种互连配置

**bump_pitch_support**: 支持UCIe标准间距

**hybrid_bonding**: UCIe支持混合键合

**target_applications**: Chiplet互连标准化

### 应用场景

**foundry_support**: 多代工厂支持

**chiplet_support**: UCIe标准互连

**pdk_availability**: UCIe规范文档

### 生态系统

**workflow_integration**: 与EDA工具兼容

**user_base**: UCIe成员及采用者

**market_position**: Chiplet互连标准的主要推动者

### 其他信息

**tool_name**: UCIe Consortium Tools

### 不确定字段

以下字段信息尚不确定：

- latest_version
- tsv_support
- thermal_analysis
- power_delivery
- multi_physical_domain
- cost_analysis
- cloud_support

---

## Zuken CR-8000

### 基本信息

**vendor**: Zuken

**release_year**: 2018

**license_model**: 永久授权/订阅

**integration_type**: 2.5D/3D

### 技术特性

**tsv_support**: 封装级TSV设计支持

**thermal_analysis**: 系统级热分析

**signal_integrity**: PCB-封装-芯片协同信号完整性

**power_delivery**: 系统级电源完整性

**physical_verification**: 设计规则检查

**die_stacking_config**: 支持芯片-封装-PCB协同设计

**multi_physical_domain**: 支持系统级多物理场分析

**target_applications**: 芯片-封装-PCB协同设计、系统级封装

### 应用场景

**foundry_support**: 主流封装工艺支持

**chiplet_support**: Chiplet集成设计

**cost_analysis**: 设计成本估算

**pdk_availability**: 封装PDK支持

### 生态系统

**workflow_integration**: 与IC设计工具数据交换

**user_base**: 系统封装设计师

**market_position**: 芯片-封装-PCB协同设计领域的重要工具

### 其他信息

**tool_name**: Zuken CR-8000

### 不确定字段

以下字段信息尚不确定：

- latest_version
- bump_pitch_support
- hybrid_bonding
- cloud_support

---
