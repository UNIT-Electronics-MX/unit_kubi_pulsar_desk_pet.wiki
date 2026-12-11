#!/usr/bin/env python3
"""
Script to create smooth GIFs with cross-fade transitions.
Normalizes image sizes and centers them on white background.
Uses natural sorting for correct Step1->Step10 order.
"""

import os
from PIL import Image
import glob
import re

def natural_sort_key(text):
    """Sort text with numbers naturally (Step1, Step2, ..., Step10)"""
    return [int(c) if c.isdigit() else c.lower() for c in re.split('([0-9]+)', text)]

def get_max_dimensions(image_paths):
    """Get the maximum width and height from a list of images."""
    max_width = 0
    max_height = 0
    
    for path in image_paths:
        with Image.open(path) as img:
            width, height = img.size
            max_width = max(max_width, width)
            max_height = max(max_height, height)
    
    return max_width, max_height

def center_image_on_white(img, target_width, target_height):
    """Center an image on a white background of target size."""
    white_bg = Image.new('RGB', (target_width, target_height), 'white')
    
    if img.mode != 'RGB':
        img = img.convert('RGB')
    
    x = (target_width - img.width) // 2
    y = (target_height - img.height) // 2
    
    white_bg.paste(img, (x, y))
    
    return white_bg

def blend_images(img1, img2, alpha):
    """Blend two images with given alpha (0.0 to 1.0)."""
    return Image.blend(img1, img2, alpha)

def create_gif_smooth(input_folder, output_path, custom_durations=None, transition_frames=0):
    """Create a GIF with smooth cross-fade transitions."""
    
    # Get all PNG files sorted naturally
    image_paths = sorted(glob.glob(os.path.join(input_folder, '*.png')), key=natural_sort_key)
    
    if not image_paths:
        print(f"No images found in {input_folder}")
        return
    
    print(f"Found {len(image_paths)} images")
    
    # Get maximum dimensions
    max_width, max_height = get_max_dimensions(image_paths)
    print(f"Maximum dimensions: {max_width}x{max_height}")
    
    # Load and center all images
    centered_images = []
    base_durations = custom_durations if custom_durations else [400] * len(image_paths)
    
    for i, path in enumerate(image_paths):
        print(f"Loading {i+1}/{len(image_paths)}: {os.path.basename(path)}")
        with Image.open(path) as img:
            centered = center_image_on_white(img, max_width, max_height)
            centered_images.append(centered)
    
    # Create frames with minimal or no transitions
    frames = []
    durations = []
    transition_duration = 40  # Very fast transitions
    
    for i in range(len(centered_images)):
        # Add main frame
        frames.append(centered_images[i])
        durations.append(base_durations[i])
        print(f"Frame {i+1}: {os.path.basename(image_paths[i])} - {base_durations[i]}ms")
        
        # Add minimal transition frames (only if enabled)
        if transition_frames > 0 and i < len(centered_images) - 1:
            next_img = centered_images[i + 1]
            
            for t in range(1, transition_frames + 1):
                alpha = t / (transition_frames + 1)
                blended = blend_images(centered_images[i], next_img, alpha)
                frames.append(blended)
                durations.append(transition_duration)
            
            print(f"  + {transition_frames} transition frames ({transition_duration}ms each)")
    
    # Save as GIF
    if frames:
        print(f"Creating GIF: {output_path}")
        print(f"Total frames: {len(frames)}")
        frames[0].save(
            output_path,
            save_all=True,
            append_images=frames[1:],
            duration=durations,
            loop=0,
            optimize=False
        )
        print(f"✓ GIF created successfully!")
    else:
        print("No frames to save")

def create_rotation_gif_smooth(general_folder, output_path, transition_frames=0):
    """Create a smooth rotation GIF with cross-fade transitions."""
    
    rotation_sequence = [
        'Front.png',
        'Right.png',
        'Back.png',
        'Right.png',
        'Front.png',
        'Isometric.png',
        'Top.png',
        'Isometric.png',
        'Front.png',
    ]
    
    print(f"Creating rotation sequence with {len(rotation_sequence)} base frames")
    
    # Get paths for rotation images
    image_paths = []
    for img_name in rotation_sequence:
        img_path = os.path.join(general_folder, img_name)
        if os.path.exists(img_path):
            image_paths.append(img_path)
        else:
            print(f"Warning: {img_name} not found, skipping")
    
    if not image_paths:
        print(f"No rotation images found")
        return
    
    print(f"Found {len(image_paths)} rotation frames")
    
    # Get maximum dimensions
    max_width, max_height = get_max_dimensions(image_paths)
    print(f"Maximum dimensions: {max_width}x{max_height}")
    
    # Load and center all images
    centered_images = []
    for i, path in enumerate(image_paths):
        print(f"Loading {i+1}/{len(image_paths)}: {os.path.basename(path)}")
        with Image.open(path) as img:
            centered = center_image_on_white(img, max_width, max_height)
            centered_images.append(centered)
    
    # Create frames with minimal transitions
    frames = []
    durations = []
    frame_duration = 550
    transition_duration = 100
    
    for i in range(len(centered_images)):
        # Add main frame
        frames.append(centered_images[i])
        durations.append(frame_duration)
        
        # Add minimal transition to next frame (if enabled)
        if transition_frames > 0 and i < len(centered_images) - 1:
            next_img = centered_images[i + 1]
            for t in range(1, transition_frames + 1):
                alpha = t / (transition_frames + 1)
                blended = blend_images(centered_images[i], next_img, alpha)
                frames.append(blended)
                durations.append(transition_duration)
    
    # Save as GIF
    if frames:
        print(f"Creating rotation GIF: {output_path}")
        print(f"Total frames: {len(frames)}")
        frames[0].save(
            output_path,
            save_all=True,
            append_images=frames[1:],
            duration=durations,
            loop=0,
            optimize=False
        )
        print(f"✓ Rotation GIF created successfully!")

def main():
    # Script is in assets/script/, need to go up to wiki root
    base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    assets_dir = os.path.join(base_dir, 'assets')
    
    assemble_folder = os.path.join(assets_dir, 'Assemble')
    general_folder = os.path.join(assets_dir, 'General')
    
    assemble_gif = os.path.join(assets_dir, 'assembly_animation.gif')
    rotation_gif = os.path.join(assets_dir, 'rotation_animation.gif')
    
    # Duraciones optimizadas para assembly (sin transiciones borrosas)
    assembly_durations = [
        800,   # Step1-1
        600,   # Step1-2
        700,   # Step2-1
        600,   # Step2-2
        600,   # Step2-3
        600,   # Step2-4
        700,   # Step3-1
        800,   # Step3-2
        700,   # Step4-1
        600,   # Step4-2
        700,   # Step5-1
        600,   # Step5-2
        800,   # Step6
        700,   # Step7-1
        600,   # Step7-2
        700,   # Step8-1
        600,   # Step8-2
        700,   # Step9-1
        800,   # Step9-2
        550,   # Step10-1
        550,   # Step10-2
    ]
    
    print("=" * 60)
    print("Creating Assembly GIF (Smooth - No Blur)")
    print("Natural order: Step1 -> Step10")
    print("Clear frames with optimized timing")
    print("=" * 60)
    create_gif_smooth(assemble_folder, assemble_gif, custom_durations=assembly_durations, transition_frames=0)
    
    print("\n" + "=" * 60)
    print("Creating 3D Rotation GIF (Smooth - No Blur)")
    print("=" * 60)
    create_rotation_gif_smooth(general_folder, rotation_gif, transition_frames=0)
    
    print("\n" + "=" * 60)
    print("Done! Smooth GIFs created:")
    print(f"  - {assemble_gif}")
    print(f"  - {rotation_gif}")
    print("=" * 60)

if __name__ == "__main__":
    main()
