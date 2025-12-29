# HY-WorldPlay 部署指南

## 📋 项目信息

- **项目名称**: HY-World 1.5 (WorldPlay)
- **开发者**: 腾讯混元团队
- **GitHub**: https://github.com/Tencent-Hunyuan/HY-WorldPlay
- **官网**: https://3d-models.hunyuan.tencent.com/world/
- **技术报告**: https://3d-models.hunyuan.tencent.com/world/world1_5/HYWorld_1.5_Tech_Report.pdf

## ✅ 商业化许可分析

### 许可证类型
Tencent HY-WorldPlay Community License Agreement

### 商业使用条款（重要！）

✅ **可以商用的情况**:
- 月活跃用户 < 100万
- 在允许的地区使用（排除欧盟、英国、韩国）
- 遵守使用规范

⚠️ **需要申请许可的情况**:
- 月活跃用户 > 100万
- 需要联系: hunyuan3d@tencent.com

### 适用场景

✅ **完美适合您的室内设计应用**:
1. 初创阶段用户量 < 100万
2. 国内市场（中国大陆允许）
3. 正规商业用途

## 🎯 核心功能

### 1. 实时交互世界模型
- **实时生成**: 24 FPS
- **长期一致性**: 125+ 帧几何一致
- **相机控制**: 6自由度相机轨迹

### 2. 输入输出

**输入**:
- 单张图片（I2V模式）
- 文字提示（可选）
- 相机轨迹控制（WASD + 视角）

**输出**:
- 高质量视频（480p，支持扩展）
- 多角度一致视图
- 3D几何一致场景

### 3. 三种模型选择

| 模型类型 | 速度 | 质量 | 推荐场景 |
|---------|------|------|---------|
| Bidirectional | 慢 | 最高 | 最终交付 |
| Autoregressive | 中等 | 高 | 平衡选择 |
| Distilled | **快** | 中-高 | **实时预览** ⭐ |

## 🖥️ 系统要求

### 硬件要求

**最低配置**:
- GPU: 1x A100 (40GB)
- RAM: 64GB
- 存储: 200GB SSD

**推荐配置**:
- GPU: 8x A100 (并行推理)
- RAM: 128GB+
- 存储: 500GB SSD

**您的环境** (CentOS 7):
- ✅ GPU 集群可用（slurm）
- ✅ 存储充足
- ✅ l2s 环境（Python 3.12, PyTorch 2.6.0）

### 软件要求

- Python >= 3.9
- PyTorch >= 2.6.0 ✅
- CUDA 12.1+ ✅
- Flash Attention (可选但推荐)

## 📦 安装步骤

### 方案1: 使用安装脚本（推荐）

```bash
cd /mnt/petrelfs/gujiawei/jiawei/spatial-3d/HY-WorldPlay
bash install.sh
```

### 方案2: 手动安装

```bash
# 1. 关闭代理
proxy_off

# 2. 激活环境
conda activate l2s

# 3. 安装依赖
pip install -r requirements.txt \
  -i https://pypi.tuna.tsinghua.edu.cn/simple \
  --extra-index-url https://download.pytorch.org/whl/cu121

# 4. 验证安装
python -c "import torch; print(torch.__version__)"
python -c "import diffusers; print(diffusers.__version__)"
```

## 📥 下载模型

### 模型大小和存储

| 模型 | 大小 | 说明 |
|------|------|------|
| 基础模型 | ~30GB | HunyuanVideo-1.5 |
| Action模型（AR） | ~5GB | Autoregressive |
| Action模型（BI） | ~5GB | Bidirectional |
| Action模型（Distill） | ~5GB | Distilled (快速) |
| **总计** | **~45GB** | 全部模型 |

### 下载方式

**选项1: 使用官方脚本（推荐）**

```bash
# 开启代理访问 HuggingFace
proxy_on

# 运行下载脚本
python download_models.py

# 脚本会自动：
# 1. 从 HuggingFace 下载所有模型
# 2. 保存到 ./ckpts/
# 3. 打印配置路径
```

**选项2: 使用国内镜像**

```bash
# 关闭代理
proxy_off

# 使用 HF_ENDPOINT 镜像
HF_ENDPOINT=https://hf-mirror.com python download_models.py
```

**选项3: 手动下载**

访问: https://huggingface.co/tencent/HY-WorldPlay

下载到: `/mnt/petrelfs/share_data/quxiaoye/models/HY-WorldPlay/`

## ⚙️ 配置

### 1. 更新 run.sh

下载完成后，`download_models.py` 会打印路径，更新 `run.sh`:

```bash
MODEL_PATH=/path/to/hunyuanvideo-1.5
AR_ACTION_MODEL_PATH=/path/to/ar_model
BI_ACTION_MODEL_PATH=/path/to/bidirectional_model
AR_DISTILL_ACTION_MODEL_PATH=/path/to/ar_distilled_action_model
```

### 2. 配置输入

```bash
# 输入图片（必需）
IMAGE_PATH=./assets/img/test.png

# 提示词（可选，描述场景）
PROMPT='A modern living room with large windows...'

# 相机轨迹（WASD控制）
POSE='w-3, right-0.5, d-2'  # 前进3秒, 右转0.5秒, 右移2秒

# 生成帧数
NUM_FRAMES=125  # 约5秒视频 @ 24 FPS
```

### 3. 相机控制说明

**支持的操作**:
- `w`: 前进
- `s`: 后退
- `a`: 左移
- `d`: 右移
- `up`: 向上看
- `down`: 向下看
- `left`: 向左转
- `right`: 向右转

**示例轨迹**:
```bash
# 简单前进
POSE='w-6'

# 复杂轨迹：前进3秒，右转，右移
POSE='w-3, right-0.5, d-4'

# 巡房效果：前进，右转90度，再前进
POSE='w-2, right-1, w-2, right-1, w-2'
```

## 🚀 运行推理

### 快速测试（Distilled模型，最快）

```bash
cd /mnt/petrelfs/gujiawei/jiawei/spatial-3d/HY-WorldPlay

# 单GPU测试
bash run.sh
```

### 多GPU并行（8卡，最快）

编辑 `run.sh`:
```bash
N_INFERENCE_GPU=8  # 使用8个GPU并行
```

### Slurm 集群运行

```bash
srun --partition=ai_moe2 \
  --gres=gpu:8 \
  --ntasks-per-node=1 \
  -c 32 \
  bash run.sh
```

## 📊 性能预期

### 生成速度

| 配置 | 帧数 | 时长 | 生成时间 |
|------|------|------|---------|
| 1x A100 (Distilled) | 125 | 5秒 | ~2分钟 |
| 8x A100 (Distilled) | 125 | 5秒 | ~30秒 |
| 8x A100 (AR) | 125 | 5秒 | ~5分钟 |

### 质量指标

根据论文评估：
- PSNR: 21.92 (最高)
- SSIM: 0.702 (最高)
- 几何一致性: 业界领先

## 🎨 应用场景示例

### 场景1: 室内设计多角度展示

```python
# 输入：客厅设计图
IMAGE_PATH = "designs/living_room.png"
PROMPT = "A modern living room with minimalist furniture"

# 生成多个视角
poses = [
    'w-3',           # 从入口向前走
    'w-2, right-1, w-2',  # 环绕沙发
    'w-1, left-0.5, w-1',  # 查看左侧区域
]

for i, pose in enumerate(poses):
    # 修改 run.sh 中的 POSE
    # 运行生成
    # 输出: view_{i}.mp4
```

### 场景2: 房间巡视动画

```bash
# 完整房间巡视（模拟客户看房）
POSE='w-3, right-1, w-3, right-1, w-3, right-1, w-3'
NUM_FRAMES=250  # 10秒视频

# 输出：完整的环绕视频
```

### 场景3: 特定角度细节展示

```bash
# 展示特定家具细节
POSE='w-2, down-0.3'  # 向前走并向下看桌面
POSE='w-1, up-0.5'     # 向前走并向上看吊灯
```

## 🔧 故障排除

### 问题1: OOM (显存不足)

**解决方案**:
```bash
# 减少帧数
NUM_FRAMES=64  # 从125减到64

# 或降低分辨率（待支持）
# RESOLUTION=360p
```

### 问题2: 下载模型失败

**解决方案**:
```bash
# 使用镜像站
proxy_off
HF_ENDPOINT=https://hf-mirror.com python download_models.py
```

### 问题3: 生成质量不佳

**解决方案**:
1. 使用更好的模型：Autoregressive > Distilled
2. 优化提示词
3. 增加 num_inference_steps

## 📈 与 SAM-3D 的对比

| 特性 | SAM-3D | HY-WorldPlay | 推荐场景 |
|------|---------|--------------|---------|
| 输入 | 单张图 + mask | 单张图 | WorldPlay 更简单 |
| 输出 | 3D模型(.ply/.glb) | 多角度视频(.mp4) | 看需求 |
| 实时性 | ❌ 慢（5-10分钟） | ✅ 快（30秒-2分钟） | WorldPlay 更快 |
| 几何一致性 | ✅ 高 | ✅ 高 | 两者都好 |
| 可编辑性 | ✅ 高（3D模型） | ⚠️ 中（视频） | SAM-3D 更灵活 |
| 商业许可 | ❌ 非商业 | ✅ 商业友好 | **WorldPlay 胜** |

### 混合使用建议

```
快速预览阶段:
  HY-WorldPlay 生成多角度视频 → 客户确认视角和布局
  
最终交付阶段:
  SAM-3D 生成高质量3D模型 → 可编辑、可修改
```

## 📚 相关资源

### 官方资源
- [官方网站](https://3d-models.hunyuan.tencent.com/world/)
- [GitHub仓库](https://github.com/Tencent-Hunyuan/HY-WorldPlay)
- [HuggingFace模型](https://huggingface.co/tencent/HY-WorldPlay)
- [技术报告](https://3d-models.hunyuan.tencent.com/world/world1_5/HYWorld_1.5_Tech_Report.pdf)

### 社区资源
- Discord: https://discord.gg/dNBrdrGGMa
- Twitter: @TencentHunyuan

## 🎯 下一步

### 立即可做
1. ✅ 代码已克隆
2. ⏳ 安装依赖: `bash install.sh`
3. ⏳ 下载模型: `python download_models.py`
4. ⏳ 运行测试: `bash run.sh`

### 本周计划
1. 测试不同相机轨迹
2. 优化提示词
3. 生成室内设计案例
4. 评估与 SAM-3D 的互补性

### 长期规划
1. 集成到设计工作流
2. 开发自动化脚本
3. 构建 Web 界面
4. 商业化部署

## 💡 最佳实践

### 1. 输入图片准备
- 分辨率: 建议 1080p+
- 格式: PNG/JPEG
- 内容: 清晰的室内场景
- 光照: 均匀自然光

### 2. 提示词优化
```python
# 好的提示词
"A modern minimalist living room with floor-to-ceiling windows, 
 white walls, wooden floor, contemporary furniture, natural lighting,
 plants in the corner, peaceful atmosphere"

# 避免的提示词
"nice room"  # 太模糊
```

### 3. 相机轨迹设计
- 自然流畅：模拟人眼观察
- 速度适中：每个动作1-3秒
- 突出重点：在关键区域停留

## 📝 待办事项

- [ ] 完成依赖安装
- [ ] 下载全部模型（~45GB）
- [ ] 运行官方demo测试
- [ ] 测试室内设计图片
- [ ] 优化相机轨迹
- [ ] 生成多角度组图
- [ ] 评估商业可行性
- [ ] 编写自动化脚本

---

**创建时间**: 2025-12-25
**文档版本**: 1.0
**作者**: AI Assistant for @gujiawei

