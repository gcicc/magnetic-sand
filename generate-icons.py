#!/usr/bin/env python3
"""Generate icons for Magnetic Sand PWA."""

from PIL import Image, ImageDraw, ImageFont
import os

# Colors matching theme
BG = '#0d1117'
ACCENT = '#c4a882'
NORTH = '#ff6b6b'
SOUTH = '#4ecdc4'

def create_icon(size, maskable=False):
    """Create app icon with field line pattern."""
    img = Image.new('RGBA', (size, size), color=BG if not maskable else (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Padding for safe zone
    pad = int(size * 0.1) if maskable else int(size * 0.05)
    inner_size = size - (pad * 2)

    # Draw two magnetic poles
    pole_h = inner_size // 3
    pole_w = inner_size // 2

    # North pole (red)
    north_box = [pad, pad, pad + pole_w, pad + pole_h]
    draw.rectangle(north_box, fill=NORTH)

    # South pole (teal)
    south_box = [pad + pole_w, pad, pad + inner_size, pad + pole_h]
    draw.rectangle(south_box, fill=SOUTH)

    # Field lines between poles
    line_y_start = pad + pole_h
    line_y_end = pad + inner_size
    line_spacing = max(3, inner_size // 8)

    for x in range(pad, pad + inner_size, line_spacing):
        # Curved field line
        draw.line([(x, line_y_start), (x, line_y_end)], fill=ACCENT, width=1)

    # Center square outline
    center = pad + inner_size // 2
    outline_margin = int(size * 0.15)
    draw.rectangle(
        [center - outline_margin, center - outline_margin,
         center + outline_margin, center + outline_margin],
        outline=ACCENT,
        width=2
    )

    return img

def create_screenshot(width, height):
    """Create app store screenshot."""
    img = Image.new('RGB', (width, height), color=BG)
    draw = ImageDraw.Draw(img)

    # Simple field visualization
    cx = width // 2
    cy = height // 2

    # Draw magnets
    magnet_w, magnet_h = 40, 60

    # North pole
    draw.rectangle(
        [cx - magnet_w, cy - magnet_h, cx + magnet_w, cy - magnet_h // 2],
        fill=NORTH
    )

    # South pole
    draw.rectangle(
        [cx - magnet_w, cy - magnet_h // 2, cx + magnet_w, cy + magnet_h],
        fill=SOUTH
    )

    # Field lines
    for x in range(cx - 80, cx + 81, 20):
        draw.line([(x, cy + magnet_h + 20), (x, height - 40)], fill=ACCENT, width=2)

    # Title and instructions
    try:
        # Use default font if unavailable
        font_large = ImageFont.load_default()
        font_small = ImageFont.load_default()
    except:
        font_large = font_small = ImageFont.load_default()

    draw.text((cx, 40), "Magnetic Sand", fill=ACCENT, anchor="mm", font=font_large)
    draw.text((cx, height - 80), "Tap to place magnets\nDrag to move", fill='#8b949e', anchor="mm", font=font_small)

    return img

# Create all icon sizes
sizes = [96, 192, 512]
for size in sizes:
    # Regular icon
    icon = create_icon(size, maskable=False)
    icon.save(f'icon-{size}.png')
    print(f'Created icon-{size}.png')

    # Maskable icon
    icon_mask = create_icon(size, maskable=True)
    icon_mask.save(f'icon-{size}-maskable.png')
    print(f'Created icon-{size}-maskable.png')

# Create screenshots
create_screenshot(540, 720).save('screenshot-1.png')
print('Created screenshot-1.png')

create_screenshot(540, 720).save('screenshot-2.png')
print('Created screenshot-2.png')

print('\nAll icons generated successfully!')
