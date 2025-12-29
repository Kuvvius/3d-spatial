# 3D World Model for Interior Design

Production-ready 3D visualization toolkit for interior design, featuring two complementary approaches for different use cases.

## Overview

This repository provides automated tools for generating immersive interior design visualizations:

- **HY-WorldPlay**: Fast video generation for client presentations and marketing (80% use cases)
- **SAM-3D**: High-fidelity 3D modeling for VR/AR applications (20% use cases)

## Performance Comparison

| Metric | SAM-3D | HY-WorldPlay |
|--------|--------|--------------|
| Generation Time | 4-6 hours | 2 minutes |
| GPU Usage | 40GB (1x A100) | 40GB x 8 (parallel) |
| Output Format | .ply/.glb | .mp4 |
| Precision | High (editable 3D) | High (visual consistency) |
| Deployment | Complex (compilation) | Simple (pure Python) |

## Quick Start

### Environment Setup

```bash
# Create conda environment
conda create -n interior-design python=3.12
conda activate interior-design

# Install HY-WorldPlay
cd models/HY-WorldPlay
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
python download_models.py

# Install SAM-3D (optional, for high-end projects)
cd ../sam-3d-objects
pip install -r requirements.txt
```

### Basic Usage

**Option 1: Quick Video Generation (Recommended)**

```bash
cd models/HY-WorldPlay
bash run.sh
```

**Option 2: Batch Processing**

```bash
python tools/batch_generate.py
python tools/postprocess.py
```

## Workflow

```
Input: Interior design image
    ↓
[batch_generate.py] Generate multi-angle videos
    ↓
[postprocess.py] Merge, add transitions, extract keyframes
    ↓
Output: Professional virtual tour video
```

## Tools

### batch_generate.py

Automated batch video generation for multiple rooms and camera angles.

Features:
- Define scenes with custom camera trajectories
- Parallel processing across multiple rooms
- Automatic file organization

### postprocess.py

Video post-processing toolkit.

Features:
- Extract keyframes from videos
- Concatenate multiple video clips
- Add fade in/out transitions
- Batch processing pipeline

## Hardware Requirements

**Testing Environment:**
- GPU: NVIDIA A100 80GB x 8
- CPU: 128 cores
- Memory: 1TB
- System: CentOS 7.6

**Minimum Requirements:**
- GPU: NVIDIA A100 40GB x 1 (for HY-WorldPlay)
- Memory: 64GB
- Storage: 50GB (model weights)

## Performance Metrics

**HY-WorldPlay (Distilled Model):**
- Single scene: 30-45 seconds (8x A100)
- GPU utilization: 85-95%
- Output: 480p, 24 FPS, 125+ frames
- Parallel speedup: 4x

**SAM-3D:**
- Single object: 5-10 minutes (1x A100)
- GPU usage: 30-40GB
- Output formats: .ply, .glb
- Geometry precision: High

## License

**HY-WorldPlay**: Tencent Community License (commercial use allowed for MAU < 1M)  
**SAM-3D**: CC-BY-NC 4.0 (non-commercial only, attribution required)

Note: HY-WorldPlay license applies to mainland China; not applicable in EU, UK, or South Korea.

## Resources

- [HY-WorldPlay GitHub](https://github.com/Tencent-Hunyuan/HY-WorldPlay)
- [SAM-3D GitHub](https://github.com/facebookresearch/sam-3d-objects)
- [HY-WorldPlay Technical Report](https://3d-models.hunyuan.tencent.com/world/world1_5/HYWorld_1.5_Tech_Report.pdf)

## Contact

For model weights access or technical support, please contact the repository maintainer.

---

**Last Updated**: December 2025

