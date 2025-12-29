#!/usr/bin/env python3
"""
Batch video generation tool for interior design visualization.
Supports multi-room, multi-angle automated generation.
"""

import subprocess
import json
import os
from pathlib import Path
from typing import Dict, List

# Scene configuration
SCENES = {
    'living_room': {
        'image': 'designs/living.png',
        'poses': ['w-3', 'w-2,right-1,w-2', 'right-2'],
        'prompt': 'Modern living room with large windows'
    },
    'bedroom': {
        'image': 'designs/bedroom.png',
        'poses': ['w-2', 'w-1,right-0.5,w-1'],
        'prompt': 'Minimalist bedroom with natural light'
    },
    'kitchen': {
        'image': 'designs/kitchen.png',
        'poses': ['w-3', 'left-1,w-2', 'd-2'],
        'prompt': 'Contemporary kitchen with island'
    }
}

# Generation parameters
CONFIG = {
    'num_gpus': 8,
    'video_length': 125,
    'width': 832,
    'height': 480,
    'num_inference_steps': 4,
    'model_type': 'ar',
    'output_dir': './outputs'
}


def generate_video(scene_name: str, config: Dict, view_index: int, pose: str) -> str:
    """
    Generate single video for specified scene and camera pose.
    
    Args:
        scene_name: Scene identifier
        config: Scene configuration
        view_index: Camera angle index
        pose: Camera trajectory string (e.g., 'w-3,right-1')
    
    Returns:
        Output video path
    """
    output_path = os.path.join(
        CONFIG['output_dir'],
        f"{scene_name}_view{view_index}.mp4"
    )
    
    cmd = f"""
    torchrun --nproc_per_node={CONFIG['num_gpus']} generate.py \
      --image_path {config['image']} \
      --prompt "{config['prompt']}" \
      --pose "{pose}" \
      --video_length {CONFIG['video_length']} \
      --width {CONFIG['width']} \
      --height {CONFIG['height']} \
      --num_inference_steps {CONFIG['num_inference_steps']} \
      --model_type {CONFIG['model_type']} \
      --output_path {output_path}
    """
    
    print(f"Generating: {scene_name} - View {view_index}")
    subprocess.run(cmd, shell=True, check=True)
    print(f"Completed: {output_path}")
    
    return output_path


def batch_generate(scenes: Dict = None) -> Dict[str, List[str]]:
    """
    Batch generate videos for all scenes and angles.
    
    Args:
        scenes: Scene configuration dict (uses SCENES if None)
    
    Returns:
        Dict mapping scene names to list of video paths
    """
    if scenes is None:
        scenes = SCENES
    
    os.makedirs(CONFIG['output_dir'], exist_ok=True)
    
    results = {}
    
    for scene_name, scene_config in scenes.items():
        print(f"\n{'='*60}")
        print(f"Processing scene: {scene_name}")
        print(f"{'='*60}")
        
        video_paths = []
        for i, pose in enumerate(scene_config['poses']):
            try:
                output_path = generate_video(scene_name, scene_config, i, pose)
                video_paths.append(output_path)
            except subprocess.CalledProcessError as e:
                print(f"Error generating {scene_name} view {i}: {e}")
                continue
        
        results[scene_name] = video_paths
        print(f"\nCompleted {scene_name}: {len(video_paths)} videos generated")
    
    # Save manifest
    manifest_path = os.path.join(CONFIG['output_dir'], 'manifest.json')
    with open(manifest_path, 'w') as f:
        json.dump(results, f, indent=2)
    print(f"\nManifest saved to: {manifest_path}")
    
    return results


if __name__ == '__main__':
    import argparse
    
    parser = argparse.ArgumentParser(description='Batch video generation for interior design')
    parser.add_argument('--config', type=str, help='Custom scene config JSON file')
    parser.add_argument('--output-dir', type=str, default='./outputs', help='Output directory')
    parser.add_argument('--num-gpus', type=int, default=8, help='Number of GPUs')
    
    args = parser.parse_args()
    
    if args.output_dir:
        CONFIG['output_dir'] = args.output_dir
    if args.num_gpus:
        CONFIG['num_gpus'] = args.num_gpus
    
    scenes = SCENES
    if args.config:
        with open(args.config) as f:
            scenes = json.load(f)
    
    results = batch_generate(scenes)
    
    print("\n" + "="*60)
    print("BATCH GENERATION COMPLETE")
    print("="*60)
    for scene, videos in results.items():
        print(f"{scene}: {len(videos)} videos")

