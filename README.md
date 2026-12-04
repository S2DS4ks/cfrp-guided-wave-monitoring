# Guided-Wave Analysis of CFRP Bolted Joints

[简体中文](README_CN.md)

**Technical stack** · MATLAB, ultrasonic waveform processing

## Project Overview

Compare ultrasonic guided-wave measurements across loading and unloading conditions.

## System Architecture

```mermaid
flowchart LR
    A["Recorded waveforms"]
    B["DC removal and unit conversion"]
    C["Stacked waves and peak-to-peak feature"]
    D["Loading and unloading comparison"]
    A --> B --> C --> D
```


## Mathematical Modeling

$$
v_c(t)=v(t)-\overline v,\qquad A_{pp}=\max_t v_c(t)-\min_t v_c(t)
$$

## Algorithms and Implementation

The scripts remove DC offset, convert units, stack waveforms and extract peak-to-peak features. A separate script includes baseline correction and moving averaging.

## Experimental or Simulation Results

Historical waveforms cover 16 loading/unloading files. Torque labels are those used in the original scripts. Detection accuracy and instrument calibration remain unverified.

The replay regenerated stacked traces and peak-to-peak comparisons. The recorded input-channel amplitude changes by roughly two orders of magnitude across unloading files, so normalized values require a check of excitation and channel scaling.

## Repository Structure

This public edition includes bilingual technical notes and a system diagram. The setup section describes the historical engineering environment and entry points.

## Installation and Usage

MATLAB. Run analysis_script.m from a scratch directory containing its expected CSV inputs. Other scripts provide waveform views.

## References and Attribution

analysis_script.m, draw_stacked.m, loading and unloading CSVs and the CFRP course/research report.

Unpublished laboratory data, report, figures and contributor roles require explicit lab and coauthor approval.

Redistribution of source artifacts is subject to their respective owners' permission.
