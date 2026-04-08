import subprocess
from pathlib import Path
import re

BASE_DIR = Path(".")
OUTPUT_DIR = BASE_DIR / "output"

OUTPUT_DIR.mkdir(exist_ok=True)


def run(cmd):
    print(" ".join(cmd))
    subprocess.run(cmd, check=True)


# ===== AUTO DETECT EPISODE FOLDERS =====
episode_folders = []

for p in BASE_DIR.iterdir():
    if p.is_dir() and re.fullmatch(r"\d+", p.name):
        episode_folders.append(p)

# ===== SORT NUMERIC =====
episode_folders.sort(key=lambda x: int(x.name))

print("\nDetected episodes:")
for ep in episode_folders:
    print(ep.name)


# ===== PROCESS =====
for folder in episode_folders:

    ep = int(folder.name)
    print(f"\n===== Processing Episode {ep} =====")

    mp4_files = list(folder.glob("*.mp4"))
    vtt_files = list(folder.glob("*.vtt"))

    if not mp4_files or not vtt_files:
        print("Missing mp4 or vtt")
        continue

    mp4 = mp4_files[0]
    vtt = vtt_files[0]

    srt = folder / "sub_vi.srt"
    output = OUTPUT_DIR / f"episode_{ep:02d}.mkv"

    try:
        # Convert
        print("Convert subtitle...")
        run([
            "ffmpeg",
            "-y",
            "-i", str(vtt),
            str(srt)
        ])

        # Mux
        print("Mux MKV...")
        run([
            "mkvmerge",
            "-o", str(output),
            str(mp4),
            "--language", "0:vie",
            "--track-name", "0:Tiếng Việt",
            str(srt)
        ])

        # cleanup
        srt.unlink(missing_ok=True)

        print(f"✅ Done {output}")

    except subprocess.CalledProcessError:
        print(f"❌ Error episode {ep}")

print("\nALL DONE")