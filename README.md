# Still Water, Setting Sun

This entry was built for the make.fun bounty 'Best Sunset Photo' (slug u-mfnakmal-best-sunset-photo-186af490).

## What the Picture Shows
A tranquil mountain-lake sunset. The sun is half-dipped behind dark, jagged peaks. A weathered wooden pier leads the viewer's eye straight toward the horizon. The vibrant pink-and-gold clouds and the setting sun are perfectly mirrored in the glassy, still water. Tall pine trees softly frame the scene on either side.

## Why It Was Chosen
Selected through a blind pairwise scoring process of four candidates against strict judge criteria, evaluated in this exact order:
1. Truly a sunset
2. Composition
3. Light and colour
4. Finish
5. Originality

## How It Runs
Executes via Python 3 to copy the image artifact into the designated output directory:

```bash
python3 main.py
```

The script copies `entry.png` to `$MAKEFUN_OUTPUT_DIR` (falling back to `/output`) and verifies the integrity of the copy byte-for-byte using SHA-256 hashes.

## Gate Compliance
- **Dimensions**: Exactly 1024x1024 pixels
- **File Size**: 283,211 bytes (well under the 1 MiB cap)
- **Format**: Valid JPEG image data meeting all platform caps