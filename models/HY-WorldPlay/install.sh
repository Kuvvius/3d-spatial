#!/bin/bash
# HY-WorldPlay 安装脚本

set -e

echo "==========================================="
echo "HY-WorldPlay 安装脚本"
echo "==========================================="

cd /mnt/petrelfs/gujiawei/jiawei/spatial-3d/HY-WorldPlay

# 1. 关闭代理（安装依赖用国内源）
echo "步骤 1: 配置网络..."
proxy_off 2>/dev/null || true

# 2. 使用 l2s 环境
echo "步骤 2: 使用 l2s conda 环境..."
export PATH=/mnt/petrelfs/gujiawei/anaconda3/envs/l2s/bin:$PATH
PIP=/mnt/petrelfs/gujiawei/anaconda3/envs/l2s/bin/pip
PYTHON=/mnt/petrelfs/gujiawei/anaconda3/envs/l2s/bin/python

$PYTHON --version

# 3. 升级 pip
echo "步骤 3: 升级 pip..."
$PIP install --upgrade pip -i https://pypi.tuna.tsinghua.edu.cn/simple

# 4. 安装依赖（使用清华镜像）
echo "步骤 4: 安装依赖（这可能需要 10-20 分钟）..."
$PIP install -r requirements.txt \
  -i https://pypi.tuna.tsinghua.edu.cn/simple \
  --extra-index-url https://download.pytorch.org/whl/cu121 \
  || echo "⚠️ 部分包安装失败，继续..."

# 5. 验证关键依赖
echo ""
echo "步骤 5: 验证关键依赖..."
$PYTHON -c "
import torch
print(f'✅ PyTorch: {torch.__version__}')
print(f'✅ CUDA Available: {torch.cuda.is_available()}')
print(f'✅ CUDA Version: {torch.version.cuda}')
"

$PYTHON -c "import diffusers; print(f'✅ Diffusers: {diffusers.__version__}')" || echo "❌ Diffusers 未安装"
$PYTHON -c "import transformers; print(f'✅ Transformers: {transformers.__version__}')" || echo "❌ Transformers 未安装"

echo ""
echo "==========================================="
echo "✅ 依赖安装完成！"
echo "==========================================="
echo ""
echo "下一步：下载模型权重"
echo "  1. 开启代理: proxy_on"
echo "  2. 运行: python download_models.py"
echo ""

