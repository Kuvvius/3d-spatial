#!/usr/bin/env python3
"""
Video post-processing toolkit for interior design visualization.
Supports keyframe extraction, video concatenation, and transition effects.
"""

import ffmpeg
import os
from pathlib import Path
from typing import List, Union, Optional


def extract_frames(
    video_path: Union[str, Path],
    output_dir: Union[str, Path],
    fps: float = 1/3
) -> None:
    """
    Extract keyframes from video.
    
    Args:
        video_path: Input video path
        output_dir: Output directory for frames
        fps: Frame extraction rate (default: 1/3, one frame per 3 seconds)
    """
    os.makedirs(output_dir, exist_ok=True)
    
    output_pattern = os.path.join(output_dir, 'frame_%03d.png')
    
    (
        ffmpeg
        .input(video_path)
        .filter('fps', fps=fps)
        .output(output_pattern)
        .overwrite_output()
        .run(quiet=True)
    )
    
    print(f"Frames saved to: {output_dir}")


def concat_videos(
    video_list: List[Union[str, Path]],
    output_path: Union[str, Path],
    filelist_path: str = 'filelist.txt'
) -> None:
    """
    Concatenate multiple video files.
    
    Args:
        video_list: List of video file paths
        output_path: Output video path
        filelist_path: Temporary file list path (auto-cleaned)
    """
    try:
        with open(filelist_path, 'w', encoding='utf-8') as f:
            for video in video_list:
                abs_path = os.path.abspath(video)
                f.write(f"file '{abs_path}'\n")
        
        (
            ffmpeg
            .input(filelist_path, format='concat', safe=0)
            .output(output_path, c='copy')
            .overwrite_output()
            .run(quiet=True)
        )
        
        print(f"Videos concatenated to: {output_path}")
        
    finally:
        if os.path.exists(filelist_path):
            os.remove(filelist_path)


def add_transitions(
    video_path: Union[str, Path],
    output_path: Union[str, Path],
    fade_in_duration: float = 0.5,
    fade_out_duration: float = 0.5,
    fade_out_start: Optional[float] = None
) -> None:
    """
    Add fade in/out transitions to video.
    
    Args:
        video_path: Input video path
        output_path: Output video path
        fade_in_duration: Fade in duration (seconds)
        fade_out_duration: Fade out duration (seconds)
        fade_out_start: Fade out start time (auto-calculated if None)
    """
    if fade_out_start is None:
        probe = ffmpeg.probe(video_path)
        duration = float(probe['format']['duration'])
        fade_out_start = duration - fade_out_duration
    
    (
        ffmpeg
        .input(video_path)
        .filter('fade', type='in', duration=fade_in_duration)
        .filter('fade', type='out', start_time=fade_out_start, duration=fade_out_duration)
        .output(output_path)
        .overwrite_output()
        .run(quiet=True)
    )
    
    print(f"Transitions added to: {output_path}")


def batch_process(
    input_dir: Union[str, Path],
    output_path: Union[str, Path],
    extract_frames_output: Optional[Union[str, Path]] = None
) -> None:
    """
    Batch process: concatenate all videos in directory with optional frame extraction.
    
    Args:
        input_dir: Input video directory
        output_path: Output video path
        extract_frames_output: Frame output directory (optional)
    """
    video_extensions = {'.mp4', '.avi', '.mov', '.mkv'}
    video_files = sorted([
        os.path.join(input_dir, f)
        for f in os.listdir(input_dir)
        if os.path.splitext(f)[1].lower() in video_extensions
    ])
    
    if not video_files:
        print(f"No video files found in: {input_dir}")
        return
    
    print(f"Found {len(video_files)} video files")
    
    concat_videos(video_files, output_path)
    
    if extract_frames_output:
        extract_frames(output_path, extract_frames_output)


if __name__ == '__main__':
    import argparse
    
    parser = argparse.ArgumentParser(description='Video post-processing toolkit')
    parser.add_argument('action', choices=['extract', 'concat', 'transition', 'batch'],
                       help='Processing action')
    parser.add_argument('--input', required=True, help='Input video or directory')
    parser.add_argument('--output', required=True, help='Output path')
    parser.add_argument('--fps', type=float, default=1/3, help='Frame extraction rate')
    parser.add_argument('--fade-in', type=float, default=0.5, help='Fade in duration')
    parser.add_argument('--fade-out', type=float, default=0.5, help='Fade out duration')
    parser.add_argument('--frames-dir', help='Frame output directory (for batch)')
    
    args = parser.parse_args()
    
    if args.action == 'extract':
        extract_frames(args.input, args.output, fps=args.fps)
    
    elif args.action == 'concat':
        video_list = args.input.split(',')
        concat_videos(video_list, args.output)
    
    elif args.action == 'transition':
        add_transitions(args.input, args.output,
                       fade_in_duration=args.fade_in,
                       fade_out_duration=args.fade_out)
    
    elif args.action == 'batch':
        batch_process(args.input, args.output, args.frames_dir)
    
    print("\nProcessing complete!")

