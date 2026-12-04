# CFRP 螺栓连接超声导波监测

[English](README.md)

**技术栈** · MATLAB, ultrasonic waveform processing

## 项目简介

对比 CFRP 螺栓连接加载与卸载状态下的超声导波记录。

## 系统架构

```mermaid
flowchart LR
    A["Recorded waveforms"]
    B["DC removal and unit conversion"]
    C["Stacked waves and peak-to-peak feature"]
    D["Loading and unloading comparison"]
    A --> B --> C --> D
```


## 数学模型

$$
v_c(t)=v(t)-\overline v,\qquad A_{pp}=\max_t v_c(t)-\min_t v_c(t)
$$

## 算法与实现

脚本实现去直流、单位换算、堆叠绘图和峰峰值提取。另有基线校正与移动平均脚本。

## 实验或仿真结果

有 16 份历史加载与卸载波形。扭矩标签沿用原脚本。仪器标定与识别精度尚未独立验证。

复算重绘堆叠波形和加载、卸载峰峰值对比。卸载文件的输入通道幅值存在约两个数量级的差别，比较归一化结果前需核对激励和通道量程。

## 仓库结构

公开版本提供双语技术说明和架构图。下方运行说明对应历史工程环境与入口。

## 环境与用法

需要 MATLAB。在包含相应 CSV 的临时目录运行 analysis_script.m。其他脚本提供不同波形视图。

## 证据来源与署名

analysis_script.m、draw_stacked.m、加载和卸载 CSV 与 CFRP 报告。

未公开的实验室数据、报告、图片与贡献分工需实验室及合作者授权。

原始资产的再分发须获得相应权利人的许可。
