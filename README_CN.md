# CFRP 螺栓连接超声导波监测

[English](README.md)

对比 CFRP 螺栓连接加载与卸载状态下的超声导波记录。

**技术栈** · MATLAB, ultrasonic waveform processing

## 系统架构

```mermaid
flowchart LR
    A["Recorded waveforms"]
    B["DC removal and unit conversion"]
    C["Stacked waves and peak-to-peak feature"]
    D["Loading and unloading comparison"]
    A --> B --> C --> D
```

## 导波幅值对比

去直流以后，脚本比较输出峰峰值及输出与输入的幅值比。减去常值基线不改变峰峰值。解释幅值比变化前，需要确认激励量的可比性。

$$
R_{\mathrm{pp}}=\frac{\max v_{\mathrm{out}}-\min v_{\mathrm{out}}}{\max v_{\mathrm{in}}-\min v_{\mathrm{in}}}
$$

## 历史结果与验证边界

既有数据复现了加载堆叠波形和加载、卸载幅值对比。卸载组记录的输入幅值相差约两个数量级，归一化趋势需要核对激励与通道增益后再作物理解释。

## 运行方式

**公开参考实现（本轮整理）**

Python 3.8+ 标准库。运行 `python examples/amplitude_reference.py`。保持合成输出不动、将输入放大 100 倍，幅值比从 0.6 变为 0.006。

公开参考使用通用参数或合成输入，历史结果来自各自原工程。

![本轮合成示例](figures/synthetic-normalization-sensitivity.png)

## 证据与来源

来源：波形 CSV、原峰峰值特征和堆叠绘图脚本。实验图片与波形保存在本地。
