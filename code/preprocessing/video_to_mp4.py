import subprocess
from pathlib import Path

# Input/output directories
input_dir = Path("/Data/shash/MU3D-Package/videos_wmv")
output_dir = Path("/Data/shash/MU3D-Package/videos_mp4")
output_dir.mkdir(parents=True, exist_ok=True)

# --- SETTINGS ---
TARGET_FPS = 30
USE_SQUARE_INPUT = False   # Set to False if you want 640x480 instead
SQUARE_SIZE = 224

def convert_to_mp4(input_file: Path, output_file: Path):
    """
    Convert video to MP4 (H.264 + AAC) with fixed frame rate and resolution.
    """
    # Decide on scaling filter
    if USE_SQUARE_INPUT:
        # Scale & pad to square (224x224)
        vf_filter = f"fps={TARGET_FPS},scale={SQUARE_SIZE}:{SQUARE_SIZE}:force_original_aspect_ratio=decrease," \
                    f"pad={SQUARE_SIZE}:{SQUARE_SIZE}:(ow-iw)/2:(oh-ih)/2:black"
    else:
        # Force 640x480
        vf_filter = f"fps={TARGET_FPS},scale=640:480"

    try:
        subprocess.run([
            "ffmpeg",
            "-fflags", "+genpts",              # fix PTS
            "-i", str(input_file),             # input file
            "-vf", vf_filter,                  # apply fps + scaling
            "-c:v", "libx264",                 # video codec
            "-preset", "veryfast",             # speed/size tradeoff
            "-crf", "23",                      # quality
            "-c:a", "aac",                     # audio codec
            "-b:a", "192k",                    # audio bitrate
            "-avoid_negative_ts", "make_zero", # fix timestamps
            "-y",                              # overwrite
            str(output_file)
        ], check=True)
        print(f"✅ Converted: {input_file.name} → {output_file.name}")
    except subprocess.CalledProcessError as e:
        print(f"❌ Error converting {input_file.name}: {e}")

def batch_convert_videos(input_dir: Path, output_dir: Path):
    for file in input_dir.iterdir():
        if file.is_file():
            output_file = output_dir / (file.stem + ".mp4")
            convert_to_mp4(file, output_file)

if __name__ == "__main__":
    batch_convert_videos(input_dir, output_dir)
