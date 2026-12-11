#!/usr/bin/env python3
import os
import pty
import subprocess
from PIL import Image, ImageDraw, ImageFont

FONT_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
FONT_SIZE = 20
font = ImageFont.truetype(FONT_PATH, FONT_SIZE)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC_DIR = os.path.join(BASE_DIR, "src")
OUT_DIR = os.path.join(BASE_DIR, "assets", "screenshots", "raw")
TMP_BIN = "/tmp/st5039_lab56_bins"
os.makedirs(OUT_DIR, exist_ok=True)
os.makedirs(TMP_BIN, exist_ok=True)

PROMPT = "root@ec34d732f510:/#"
BG_COLOR = (12, 12, 12)
TEXT_COLOR = (215, 215, 215)
LINE_HEIGHT = 28
PAD_X = 18
PAD_TOP = 16
PAD_BOTTOM = 20


def render_terminal(lines, out_path, width=1468):
    total_h = PAD_TOP + len(lines) * LINE_HEIGHT + PAD_BOTTOM
    img = Image.new("RGB", (width, total_h), color=BG_COLOR)
    draw = ImageDraw.Draw(img)
    y = PAD_TOP
    for line in lines:
        draw.text((PAD_X, y), line, font=font, fill=TEXT_COLOR)
        y += LINE_HEIGHT
    img.save(out_path, "PNG")
    print(f"Saved: {out_path} ({width}x{total_h})")


def run_in_pty(bin_path):
    pid, fd = pty.fork()
    if pid == 0:
        os.execv(bin_path, [bin_path])
    chunks = []
    while True:
        try:
            data = os.read(fd, 4096)
            if not data:
                break
            chunks.append(data)
        except OSError:
            break
    os.close(fd)
    os.waitpid(pid, 0)
    return b"".join(chunks).decode("utf-8", errors="replace").replace("\r\n", "\n")


def compile_and_run(name):
    src = os.path.join(SRC_DIR, f"{name}.c")
    bin_path = os.path.join(TMP_BIN, name)
    subprocess.run(["gcc", "-Wall", "-Wextra", src, "-o", bin_path], check=True)
    with open(src, "r", encoding="utf-8") as f:
        code_lines = f.read().rstrip("\n").splitlines()
    out_text = run_in_pty(bin_path)
    out_lines = out_text.splitlines()
    return code_lines, out_lines


def make_single_screenshot(name, out_filename):
    code_lines, out_lines = compile_and_run(name)
    lines = [f"{PROMPT} cat {name}.c"]
    lines.extend(code_lines)
    lines.append(f"{PROMPT} gcc {name}.c -o {name}")
    lines.append(f"{PROMPT} ./{name}")
    lines.extend(out_lines)
    lines.append(f"{PROMPT} ")
    render_terminal(lines, os.path.join(OUT_DIR, out_filename))


make_single_screenshot("type1", "01_lab5_type1.png")
make_single_screenshot("type2", "02_lab5_type2.png")
make_single_screenshot("type3", "03_lab5_type3.png")
make_single_screenshot("type4", "04_lab5_type4.png")
make_single_screenshot("process_approach", "05_lab6_process_approach.png")
make_single_screenshot("process_approach_safe", "06_lab6_process_approach_safe.png")

# Repeated-run ordering verification (10 runs compact view + summary of 25 runs)
bin_pa = os.path.join(TMP_BIN, "process_approach")
lines_reorder = [f"{PROMPT} for i in $(seq 1 25); do ./process_approach | grep Child | tr '\\n' ' '; echo; done"]
orders = {}
for i in range(1, 26):
    out_text = run_in_pty(bin_pa)
    child_ids = []
    for ln in out_text.splitlines():
        if "[Child Process " in ln:
            cid = ln.split("[Child Process ")[1].split("]")[0]
            child_ids.append(cid)
    seq = " -> ".join(child_ids)
    orders[seq] = orders.get(seq, 0) + 1
    if i <= 10:
        last_line = [ln.strip() for ln in out_text.splitlines() if ln.strip()][-1]
        parent_last = "YES" if "All children finished" in last_line else "NO"
        lines_reorder.append(f"Run {i:02d}: Child order = [{seq}] | Parent exited last: {parent_last}")
lines_reorder.append("...")
lines_reorder.append(f"Summary across 25 runs: {orders}")
lines_reorder.append(f"{PROMPT} ")
render_terminal(lines_reorder, os.path.join(OUT_DIR, "07_lab6_reordering_25runs.png"))
