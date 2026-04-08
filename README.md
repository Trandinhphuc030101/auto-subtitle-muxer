# auto-subtitle-muxer
# 🎬 Auto Subtitle Muxer
### Automated Media Processing Pipeline for NAS / Plex / Jellyfin
---
## 🚀 Project Overview
**Auto Subtitle Muxer** là một automation pipeline viết bằng Python giúp xử lý hàng loạt video episode cho media server.
Project mô phỏng một **Media Ingestion System** thường dùng trong:
* NAS Infrastructure
* Plex / Jellyfin Media Server
* Media Archiving Workflow
* DevOps Automation Pipeline
Script tự động:
✅ Detect episode folders
✅ Convert subtitle `.vtt → .srt`
✅ Rename subtitle → **Tiếng Việt**
✅ Mux subtitle vào video `.mp4`
✅ Export `.mkv` vào thư mục `output/`
✅ Zero video re-encoding (lossless)
---
## 🏗 Architecture
```
Drop Episodes
      │
      ▼
Auto Folder Detection
      │
      ▼
Subtitle Conversion (FFmpeg)
      │
      ▼
MKV Muxing (MKVToolNix)
      │
      ▼
Clean Output Directory
      │
      ▼
Ready for Plex / Jellyfin
```
---
## 📂 Project Structure
```
project/
├── 24/
│   ├── video.mp4
│   └── sub24.vtt
├── 25/
│   ├── video.mp4
│   └── sub25.vtt
├── mux_auto.py
└── output/
```
Sau khi chạy:
```
output/
├── episode_24.mkv
├── episode_25.mkv
└── episode_26.mkv
```
---
## ⚙️ Requirements
### Python

```
Python 3.9+
```
Check:

```bash
python3 --version
```
---
### FFmpeg
Dùng để convert subtitle.
**Mac**
```bash
brew install ffmpeg
```
**Ubuntu**
```bash
sudo apt install ffmpeg
```
---
### MKVToolNix
Industry-standard tool để mux MKV.
**Mac**
```bash
brew install mkvtoolnix
```
**Ubuntu**
```bash
sudo apt install mkvtoolnix
```
Verify:
```bash
mkvmerge --version
```
---
## ▶️ Usage

```bash
python3 mux_auto.py
```
Script sẽ:
* tự scan episode folders
* sort đúng thứ tự numeric
* mux subtitle
* xuất file vào `output/`
---
## ✨ Features

| Feature                | Status |
| ---------------------- | ------ |
| Auto Episode Detection | ✅ |
| Numeric Sorting        | ✅ |
| Lossless Processing    | ✅ |
| Batch Processing       | ✅ |
| Clean Output Folder    | ✅ |
| NAS Friendly           | ✅ |
---
## ⚡ Performance
* ~5–10 giây / episode
* Không re-encode video
* CPU usage thấp
* I/O optimized
---
## 🧠 Technical Highlights
* Python Automation
* Process Orchestration
* CLI Tool Integration
* Media Pipeline Design
* Linux/NAS Workflow
* DevOps Thinking
---
## 🔧 Example Command Flow
```bash
ffmpeg -i subtitle.vtt subtitle.srt
mkvmerge -o episode_24.mkv video.mp4 subtitle.srt
```
---
## 📺 Use Case

Workflow thực tế:

```
Download Episodes
        ↓
Drop into NAS Folder
        ↓
Run Automation Script
        ↓
Plex/Jellyfin Detect New Media
        ↓
Ready to Watch
```
---
## 🚀 Future Roadmap

* [ ] Parallel Processing
* [ ] Folder Watcher (auto trigger)
* [ ] Docker Container
* [ ] n8n Integration
* [ ] Web Dashboard
* [ ] GPU Transcoding Support
---
## 🐳 Planned DevOps Extension
```
Watcher → Queue → Worker → Media Library
```
## 👨‍💻 Author
**Trần Đình Phúc**
DevOps • Data • Automation • Self-Hosted Infrastructure Enthusiast
---
## ⭐ Why This Project Matters
✅ automation-first
✅ infrastructure mindset
✅ real-world NAS workflow
✅ production problem solving
