#!/usr/bin/env python3
"""
Generate procedural sound effects and adaptive launcher icons for Cool Type.
Uses only Python standard library.
"""

import wave
import math
import struct
import random
import zlib
import os
import sys

# ─── Constants ───
SAMPLE_RATE = 44100
DURATION_KEY = 0.08
DURATION_SPACE = 0.06
DURATION_RETURN = 0.15
DURATION_BELL = 0.5
DURATION_FEED = 0.3

SOUNDS_DIR = os.path.join(os.path.dirname(__file__), "..", "assets", "sounds")
ICONS_DIR = os.path.join(os.path.dirname(__file__), "..", "android", "app", "src", "main", "res")

# ─── WAV Writer ───
def write_wav(path, samples, sample_rate=SAMPLE_RATE):
    """Write 16-bit mono WAV file."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with wave.open(path, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sample_rate)
        wf.writeframes(b"".join(struct.pack("<h", int(max(-32768, min(32767, s * 32767)))) for s in samples))

# ─── Envelope ───
def adsr_envelope(length, attack=0.01, decay=0.1, sustain=0.3, release=0.05, sample_rate=SAMPLE_RATE):
    """Generate ADSR envelope."""
    env = []
    a = int(attack * sample_rate)
    d = int(decay * sample_rate)
    r = int(release * sample_rate)
    s = max(0, length - a - d - r)
    for i in range(length):
        if i < a:
            env.append(i / max(1, a))
        elif i < a + d:
            env.append(1.0 - (1.0 - sustain) * (i - a) / max(1, d))
        elif i < a + d + s:
            env.append(sustain)
        else:
            env.append(sustain * max(0, 1.0 - (i - a - d - s) / max(1, r)))
    return env

# ─── Sound Generators ───
def classic_key_variants():
    """Classic Steel: bright, crisp typewriter clicks with subtle pitch variation."""
    variants = []
    base_freqs = [1800, 2200, 2600]
    for idx, base in enumerate(base_freqs, 1):
        n = int(DURATION_KEY * SAMPLE_RATE)
        env = adsr_envelope(n, attack=0.001, decay=0.02, sustain=0.1, release=0.03)
        samples = []
        for i in range(n):
            # Slight detune per keypress
            freq = base * (1.0 + 0.02 * (idx - 2))
            t = i / SAMPLE_RATE
            # Click: fast sine + noise burst
            click = math.sin(2 * math.pi * freq * t) * math.exp(-t * 80)
            noise = (random.random() * 2 - 1) * math.exp(-t * 120)
            samples.append((click * 0.7 + noise * 0.3) * env[i])
        variants.append((f"classic_key_{idx}.wav", samples))
    return variants

def classic_space():
    """Classic spacebar: lower thock."""
    n = int(DURATION_SPACE * SAMPLE_RATE)
    env = adsr_envelope(n, attack=0.002, decay=0.03, sustain=0.15, release=0.04)
    samples = []
    for i in range(n):
        t = i / SAMPLE_RATE
        thock = math.sin(2 * math.pi * 120 * t) * math.exp(-t * 40)
        noise = (random.random() * 2 - 1) * math.exp(-t * 60)
        samples.append((thock * 0.6 + noise * 0.4) * env[i])
    return [("classic_space.wav", samples)]

def classic_return():
    """Classic return: carriage return thunk + bell."""
    n = int(DURATION_RETURN * SAMPLE_RATE)
    env = adsr_envelope(n, attack=0.005, decay=0.05, sustain=0.2, release=0.08)
    samples = []
    for i in range(n):
        t = i / SAMPLE_RATE
        thunk = math.sin(2 * math.pi * 80 * t) * math.exp(-t * 30)
        bell = math.sin(2 * math.pi * 1800 * t) * math.exp(-t * 15) * 0.3
        samples.append((thunk * 0.7 + bell * 0.3) * env[i])
    return [("classic_return.wav", samples)]

def classic_bell():
    """Classic margin bell: clear ding."""
    n = int(DURATION_BELL * SAMPLE_RATE)
    env = adsr_envelope(n, attack=0.001, decay=0.3, sustain=0.1, release=0.4)
    samples = []
    for i in range(n):
        t = i / SAMPLE_RATE
        # Two partials for bell timbre
        ding = math.sin(2 * math.pi * 1800 * t) + 0.5 * math.sin(2 * math.pi * 3600 * t)
        samples.append(ding * 0.4 * env[i])
    return [("classic_bell.wav", samples)]

def classic_feed():
    """Classic paper feed: motor whir."""
    n = int(DURATION_FEED * SAMPLE_RATE)
    env = adsr_envelope(n, attack=0.02, decay=0.1, sustain=0.5, release=0.1)
    samples = []
    for i in range(n):
        t = i / SAMPLE_RATE
        motor = math.sin(2 * math.pi * 60 * t) * 0.5
        gear = math.sin(2 * math.pi * 240 * t) * 0.3
        noise = (random.random() * 2 - 1) * 0.2
        samples.append((motor + gear + noise) * env[i])
    return [("classic_feed.wav", samples)]

def heavy_key_variants():
    """Heavy Vintage: deep, mechanical clacks with resonance."""
    variants = []
    base_freqs = [350, 420, 500]
    for idx, base in enumerate(base_freqs, 1):
        n = int(DURATION_KEY * SAMPLE_RATE * 1.5)
        env = adsr_envelope(n, attack=0.003, decay=0.05, sustain=0.2, release=0.06)
        samples = []
        for i in range(n):
            t = i / SAMPLE_RATE
            # Fundamental + odd harmonics for hollow body resonance
            tone = sum(math.sin(2 * math.pi * base * (2*h+1) * t) / (2*h+1) for h in range(4))
            tone *= math.exp(-t * 25)
            impact = (random.random() * 2 - 1) * math.exp(-t * 100)
            samples.append((tone * 0.6 + impact * 0.4) * env[i])
        variants.append((f"heavy_key_{idx}.wav", samples))
    return variants

def heavy_space():
    """Heavy spacebar: deep thud."""
    n = int(DURATION_SPACE * SAMPLE_RATE * 1.5)
    env = adsr_envelope(n, attack=0.005, decay=0.08, sustain=0.3, release=0.08)
    samples = []
    for i in range(n):
        t = i / SAMPLE_RATE
        thud = math.sin(2 * math.pi * 60 * t) * math.exp(-t * 20)
        rattle = math.sin(2 * math.pi * 180 * t) * math.exp(-t * 40) * 0.3
        samples.append((thud + rattle) * env[i])
    return [("heavy_space.wav", samples)]

def heavy_return():
    """Heavy return: chunky carriage return."""
    n = int(DURATION_RETURN * SAMPLE_RATE * 1.5)
    env = adsr_envelope(n, attack=0.01, decay=0.1, sustain=0.3, release=0.1)
    samples = []
    for i in range(n):
        t = i / SAMPLE_RATE
        chunk = math.sin(2 * math.pi * 50 * t) * math.exp(-t * 15)
        spring = math.sin(2 * math.pi * 220 * t) * math.exp(-t * 30) * 0.4
        samples.append((chunk + spring) * env[i])
    return [("heavy_return.wav", samples)]

def heavy_bell():
    """Heavy bell: low gong."""
    n = int(DURATION_BELL * SAMPLE_RATE)
    env = adsr_envelope(n, attack=0.002, decay=0.5, sustain=0.1, release=0.6)
    samples = []
    for i in range(n):
        t = i / SAMPLE_RATE
        gong = math.sin(2 * math.pi * 440 * t) + 0.5 * math.sin(2 * math.pi * 880 * t) + 0.25 * math.sin(2 * math.pi * 1320 * t)
        samples.append(gong * 0.35 * env[i])
    return [("heavy_bell.wav", samples)]

# ─── PNG Writer (minimal, stdlib only) ───
def write_png(path, width, height, pixels):
    """Write RGBA PNG using only stdlib (zlib for compression)."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    # PNG signature
    png = b"\x89PNG\r\n\x1a\n"
    # IHDR chunk
    ihdr = struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0)
    png += struct.pack(">I", len(ihdr)) + b"IHDR" + ihdr + struct.pack(">I", zlib.crc32(b"IHDR" + ihdr) & 0xffffffff)
    # IDAT chunk
    raw = bytearray()
    for y in range(height):
        raw.append(0)  # filter type 0
        for x in range(width):
            r, g, b, a = pixels[y * width + x]
            raw.extend([r, g, b, a])
    compressed = zlib.compress(bytes(raw), 9)
    png += struct.pack(">I", len(compressed)) + b"IDAT" + compressed + struct.pack(">I", zlib.crc32(b"IDAT" + compressed) & 0xffffffff)
    # IEND chunk
    png += struct.pack(">I", 0) + b"IEND" + struct.pack(">I", zlib.crc32(b"IEND") & 0xffffffff)
    with open(path, "wb") as f:
        f.write(png)

def draw_rounded_rect(pixels, width, height, cx, cy, rw, rh, radius, color):
    """Draw rounded rectangle."""
    r, g, b, a = color
    for y in range(height):
        for x in range(width):
            dx = x - cx
            dy = y - cy
            # Rounded rect distance
            qx = abs(dx) - rw + radius
            qy = abs(dy) - rh + radius
            if qx < 0 and qy < 0:
                inside = True
            elif qx > 0 and qy > 0:
                inside = (qx*qx + qy*qy) <= radius*radius
            else:
                inside = True
            if inside:
                idx = y * width + x
                pixels[idx] = (r, g, b, a)

def draw_text_reticle(pixels, width, height, cx, cy, size, color):
    """Draw a simple 'T' reticle (crosshair + top bar)."""
    r, g, b, a = color
    half = size // 2
    # Horizontal top bar
    for x in range(cx - half, cx + half + 1):
        if 0 <= x < width and 0 <= cy - half < height:
            pixels[(cy - half) * width + x] = (r, g, b, a)
    # Vertical stem
    for y in range(cy - half, cy + half + 1):
        if 0 <= cx < width and 0 <= y < height:
            pixels[y * width + cx] = (r, g, b, a)

def generate_adaptive_icons():
    """Generate adaptive launcher icons for Android."""
    # Sizes: mdpi=48, hdpi=72, xhdpi=96, xxhdpi=144, xxxhdpi=192
    sizes = {
        "mipmap-mdpi": 48,
        "mipmap-hdpi": 72,
        "mipmap-xhdpi": 96,
        "mipmap-xxhdpi": 144,
        "mipmap-xxxhdpi": 192,
    }
    # Colors
    BG = (0x0A, 0x0A, 0x0A, 0xFF)      # #0A0A0A
    ROLLER = (0x33, 0x33, 0x33, 0xFF)   # matte platen roller
    RETICLE = (0xCC, 0xCC, 0xCC, 0xFF)  # light gray T
    MONO = (0xFF, 0xFF, 0xFF, 0xFF)     # monochrome white for themed icon

    for folder, size in sizes.items():
        dir_path = os.path.join(ICONS_DIR, folder)
        os.makedirs(dir_path, exist_ok=True)

        # ─── ic_launcher.png (full color adaptive) ───
        pixels = [BG] * (size * size)
        cx = cy = size // 2
        # Platen roller (rounded rect, centered, 60% width, 15% height)
        roller_w = int(size * 0.30)
        roller_h = int(size * 0.075)
        radius = int(size * 0.04)
        draw_rounded_rect(pixels, size, size, cx, cy, roller_w, roller_h, radius, ROLLER)
        # T reticle on top of roller
        reticle_size = int(size * 0.22)
        draw_text_reticle(pixels, size, size, cx, cy - roller_h - reticle_size // 2, reticle_size, RETICLE)
        write_png(os.path.join(dir_path, "ic_launcher.png"), size, size, pixels)

        # ─── ic_launcher_round.png (round mask) ───
        pixels = [BG] * (size * size)
        # Same content, round mask applied by Android
        draw_rounded_rect(pixels, size, size, cx, cy, roller_w, roller_h, radius, ROLLER)
        draw_text_reticle(pixels, size, size, cx, cy - roller_h - reticle_size // 2, reticle_size, RETICLE)
        write_png(os.path.join(dir_path, "ic_launcher_round.png"), size, size, pixels)

        # ─── ic_launcher_foreground.png (for adaptive icon layer) ───
        pixels = [(0, 0, 0, 0)] * (size * size)  # transparent background
        draw_rounded_rect(pixels, size, size, cx, cy, roller_w, roller_h, radius, ROLLER)
        draw_text_reticle(pixels, size, size, cx, cy - roller_h - reticle_size // 2, reticle_size, RETICLE)
        write_png(os.path.join(dir_path, "ic_launcher_foreground.png"), size, size, pixels)

        # ─── ic_launcher_background.png (solid #0A0A0A) ───
        pixels = [BG] * (size * size)
        write_png(os.path.join(dir_path, "ic_launcher_background.png"), size, size, pixels)

    # ─── Monochrome themed icon (Android 13+) ───
    # Place in mipmap-anydpi-v26 for API 26+ adaptive, but monochrome goes in values-night? No, separate resource.
    # We'll create a monochrome version in mipmap-anydpi-v33 (API 33 = Android 13)
    mono_dir = os.path.join(ICONS_DIR, "mipmap-anydpi-v33")
    os.makedirs(mono_dir, exist_ok=True)
    size = 192  # use highest res
    pixels = [(0, 0, 0, 0)] * (size * size)
    cx = cy = size // 2
    roller_w = int(size * 0.30)
    roller_h = int(size * 0.075)
    radius = int(size * 0.04)
    reticle_size = int(size * 0.22)
    draw_rounded_rect(pixels, size, size, cx, cy, roller_w, roller_h, radius, MONO)
    draw_text_reticle(pixels, size, size, cx, cy - roller_h - reticle_size // 2, reticle_size, MONO)
    write_png(os.path.join(mono_dir, "ic_launcher_foreground.png"), size, size, pixels)
    # Background stays transparent for monochrome themed icon

    print(f"Generated adaptive icons in {ICONS_DIR}")

def main():
    print("Generating sound effects...")
    all_sounds = (
        classic_key_variants() +
        classic_space() +
        classic_return() +
        classic_bell() +
        classic_feed() +
        heavy_key_variants() +
        heavy_space() +
        heavy_return() +
        heavy_bell()
    )
    for name, samples in all_sounds:
        path = os.path.join(SOUNDS_DIR, name)
        write_wav(path, samples)
        print(f"  {name}: {len(samples)/SAMPLE_RATE:.2f}s")

    print("\nGenerating adaptive launcher icons...")
    generate_adaptive_icons()

    print("\nDone!")

if __name__ == "__main__":
    main()
