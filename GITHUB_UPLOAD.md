# How to Upload to GitHub

## Step 1: Create a New Repository on GitHub

1. Go to https://github.com/new
2. Repository name: `3d-interior-design` (or your preferred name)
3. Description: "3D World Model for Interior Design - Fast video generation and 3D modeling toolkit"
4. Keep it Public or Private (your choice)
5. **DO NOT** initialize with README, .gitignore, or license
6. Click "Create repository"

## Step 2: Push to GitHub

After creating the repository, run these commands:

```bash
cd /mnt/petrelfs/gujiawei/jiawei/spatial-3d

# Add GitHub remote (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/3d-interior-design.git

# Push to GitHub
git push -u origin main
```

If you're using the older default branch name, use:
```bash
git branch -M main
git push -u origin main
```

## Step 3: Verify Upload

1. Go to your GitHub repository
2. Check that these files are present:
   - README.md
   - .gitignore
   - tools/batch_generate.py
   - tools/postprocess.py
   - models/HY-WorldPlay/ (code only, no weights)
   - models/sam-3d-objects/ (code only, no weights)

## Important Notes

### Files Excluded (via .gitignore):
- Model weights (.ckpt, .pth, .pt, .safetensors)
- Checkpoints directories
- Output files (.mp4, .ply, .glb)
- Python cache files
- Virtual environments

### Repository Size:
- Current commit: 480 files, ~36K lines of code
- Size: ~10-15MB (no model weights)
- Model weights are 45GB+ and excluded from Git

### Authentication:

If you encounter authentication issues:

**Option 1: Personal Access Token (Recommended)**
```bash
# Generate token at: https://github.com/settings/tokens
# Use token as password when prompted
git push -u origin main
```

**Option 2: SSH Key**
```bash
# Use SSH URL instead
git remote set-url origin git@github.com:YOUR_USERNAME/3d-interior-design.git
git push -u origin main
```

## Post-Upload Tasks

### Update README with Model Download Instructions

Add this section to your GitHub README:

```markdown
## Model Weights

Model weights are not included in this repository. Download them separately:

**HY-WorldPlay** (~45GB):
```bash
cd models/HY-WorldPlay
python download_models.py
```

**SAM-3D**:
Contact repository maintainer for access.
```

## Quick Commands Summary

```bash
# 1. Navigate to repository
cd /mnt/petrelfs/gujiawei/jiawei/spatial-3d

# 2. Add remote (replace YOUR_USERNAME)
git remote add origin https://github.com/YOUR_USERNAME/3d-interior-design.git

# 3. Rename branch to main (if needed)
git branch -M main

# 4. Push to GitHub
git push -u origin main
```

---

**Ready to upload!** Follow the steps above to push to GitHub.

