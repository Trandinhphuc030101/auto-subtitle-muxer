import os
import re
import unicodedata
import argparse
import sys

title = "Pursuit of Jade"
year = "2026"
season = 1
quality = "1080p"
# support common video/subtitle extensions
exts = (".mkv", ".mp4", ".avi", ".srt")


def choose_folder():
    parser = argparse.ArgumentParser(description="Rename episodes in a folder")
    parser.add_argument("-f", "--folder", help="Path to the folder containing the files")
    parser.add_argument("-r", "--recursive", action="store_true",
                        help="Recursively process subfolders")
    args = parser.parse_args()

    if args.folder:
        folder = args.folder.strip()
        if os.path.isdir(folder):
            return folder, args
        print("Không tìm thấy folder:", folder)
        sys.exit(1)

    # Try GUI folder chooser (tkinter) if available
    try:
        import tkinter as tk
        from tkinter import filedialog

        root = tk.Tk()
        root.withdraw()
        folder = filedialog.askdirectory(title="Chọn folder chứa phim")
        root.destroy()
        if folder:
            return folder, args
    except Exception:
        pass

    # Fallback: list subdirectories and let the user pick by number or type a path
    start = os.getcwd()
    cur = start
    while True:
        try:
            dirs = sorted([d for d in os.listdir(cur) if os.path.isdir(os.path.join(cur, d))])
            files = sorted([f for f in os.listdir(cur) if os.path.isfile(os.path.join(cur, f))])
        except Exception:
            dirs = []
            files = []

        entries = [(name, True) for name in dirs] + [(name, False) for name in files]

        print(f"\nFolder hiện tại: {cur}")
        if entries:
            for i, (name, is_dir) in enumerate(entries, start=1):
                tag = 'D' if is_dir else 'F'
                print(f"{i}. [{tag}] {name}")
        else:
            print("(Không có file hoặc thư mục)")

        print("\nNhập số để vào thư mục hoặc chọn file (chọn file sẽ chọn folder hiện tại).")
        print("Hoặc 's' chọn folder này, 'u' lên trên, 'p' nhập đường dẫn, 'q' hủy")
        choice = input("Lựa chọn: ").strip()

        if choice.lower() == 's':
            return os.path.abspath(cur), args
        if choice.lower() == 'u':
            parent = os.path.dirname(cur)
            if parent and parent != cur:
                cur = parent
            else:
                print("Đã ở thư mục gốc.")
            continue
        if choice.lower() == 'q':
            print("Hủy.")
            sys.exit(1)
        if choice.lower() == 'p':
            path = input("Nhập đường dẫn đầy đủ: ").strip()
            if os.path.isdir(path):
                return os.path.abspath(path), args
            print("Đường dẫn không tồn tại.")
            continue

        if choice.isdigit():
            idx = int(choice) - 1
            if 0 <= idx < len(entries):
                name, is_dir = entries[idx]
                if is_dir:
                    cur = os.path.join(cur, name)
                    continue
                else:
                    return os.path.abspath(cur), args
            else:
                print("Lựa chọn không hợp lệ.")
            continue

        # allow typing a path
        if os.path.isdir(choice):
            return os.path.abspath(choice), args
        print("Lựa chọn không hợp lệ, thử lại.")

    # Last resort: prompt for path
    folder = input("Nhập folder chứa phim: ").strip()
    if not os.path.isdir(folder):
        print("Không tìm thấy folder:", folder)
        sys.exit(1)
    return folder, args


def main():
    folder, args = choose_folder()

    # patterns to detect episode number: 'tap N', 'episode N', or 'S01E02'
    patterns = [
        re.compile(r'tap\s*(\d+)', re.IGNORECASE),
        re.compile(r'episode\s*(\d+)', re.IGNORECASE),
        re.compile(r'S(\d{1,2})E(\d{1,2})', re.IGNORECASE),
        re.compile(r'[^\d](\d{1,3})[^\d]*$', re.IGNORECASE),
    ]

    rename_list = []

    file_infos = []
    if args.recursive:
        for root, _, files in os.walk(folder):
            for filename in files:
                if not filename.lower().endswith(exts):
                    continue
                file_infos.append((root, filename))
    else:
        try:
            entries = os.listdir(folder)
        except Exception as e:
            print("Không thể đọc folder:", e)
            sys.exit(1)
        for filename in entries:
            if not filename.lower().endswith(exts):
                continue
            file_infos.append((folder, filename))

    for root, filename in file_infos:

        normalized = unicodedata.normalize("NFKD", filename)
        ascii_name = normalized.encode("ASCII", "ignore").decode()

        ep = None
        for p in patterns:
            m = p.search(ascii_name)
            if not m:
                continue
            groups = [g for g in m.groups() if g and g.isdigit()]
            if groups:
                try:
                    ep = int(groups[-1])
                    break
                except Exception:
                    continue

        if ep is None:
            print("⚠️ Không tìm thấy episode:", filename)
            continue

        # determine file extension from the original filename
        ext = os.path.splitext(filename)[1]
        new_name = f"{title}.{year}.S{season:02d}E{ep:02d}.{quality}{ext}"

        old_path = os.path.join(root, filename)
        new_path = os.path.join(root, new_name)

        rename_list.append((ep, old_path, new_path, filename, new_name))

    print("\n===== PREVIEW =====\n")

    rename_list.sort(key=lambda x: x[0])

    for ep, old_path, new_path, old, new in rename_list:
        try:
            rel_old = os.path.relpath(old_path, folder)
        except Exception:
            rel_old = old
        try:
            rel_new = os.path.relpath(new_path, folder)
        except Exception:
            rel_new = new

        print(rel_old)
        print(" ->", rel_new)
        print()

    print("Tổng:", len(rename_list), "file")

    confirm = input("\nRename không? (y/n): ")

    if confirm.lower() != "y":
        print("Đã hủy.")
        sys.exit(0)

    for ep, old_path, new_path, old, new in rename_list:
        try:
            os.rename(old_path, new_path)
            print("✅", old, "->", new)
        except Exception as e:
            print("❌ Lỗi khi đổi tên", old, "->", new, ":", e)

    print("\n🎉 Xong!")


if __name__ == "__main__":
    main()