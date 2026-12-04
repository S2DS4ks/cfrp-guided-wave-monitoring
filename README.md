# Guided-Wave Analysis of CFRP Bolted Joints

[简体中文](README_CN.md)

Compare ultrasonic guided-wave measurements across loading and unloading conditions.

**Technical stack** · MATLAB, ultrasonic waveform processing

## System architecture

```mermaid
flowchart LR
    A["Recorded waveforms"]
    B["DC removal and unit conversion"]
    C["Stacked waves and peak-to-peak feature"]
    D["Loading and unloading comparison"]
    A --> B --> C --> D
```

## Guided-wave amplitude comparison

After removing DC offset, the scripts compare both raw peak-to-peak output and output/input amplitude. Subtracting a constant baseline leaves peak-to-peak span unchanged. Interpreting a change in amplitude ratio requires a comparable excitation measurement.

$$
R_{\mathrm{pp}}=\frac{\max v_{\mathrm{out}}-\min v_{\mathrm{out}}}{\max v_{\mathrm{in}}-\min v_{\mathrm{in}}}
$$

## Existing results and validation boundary

The existing data reproduced stacked loading traces and a loading/unloading amplitude comparison. Recorded unloading input amplitude changed by about two orders of magnitude across groups. The normalized trends therefore require excitation and gain checks before physical interpretation.

## How to run

**Public reference implementation (this release)**

Python 3.8+ standard library. Run `python examples/amplitude_reference.py`. With unchanged synthetic output and a 100× input scaling, the ratio changes from 0.6 to 0.006.

The reference uses generic parameters or synthetic inputs. The archived results were generated from their respective historical projects.

![Synthetic reference example](figures/synthetic-normalization-sensitivity.png)

## Evidence and provenance

Sources: waveform CSVs and the original feature and trace-stacking scripts. Experimental figures and waveforms remain local.
