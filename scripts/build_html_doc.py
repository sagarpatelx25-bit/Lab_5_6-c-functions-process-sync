import base64
import os

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def b64(rel_path, mime="image/png"):
    with open(os.path.join(base_dir, rel_path), "rb") as f:
        return f"data:{mime};base64," + base64.b64encode(f.read()).decode("utf-8")


diag = b64("assets/process_pipeline_diagram.jpg", "image/jpeg")
i1 = b64("assets/screenshots/raw/01_lab5_type1.png")
i2 = b64("assets/screenshots/raw/02_lab5_type2.png")
i3 = b64("assets/screenshots/raw/03_lab5_type3.png")
i4 = b64("assets/screenshots/raw/04_lab5_type4.png")
i5 = b64("assets/screenshots/raw/05_lab6_process_approach.png")
i6 = b64("assets/screenshots/raw/06_lab6_process_approach_safe.png")
i7 = b64("assets/screenshots/raw/07_lab6_reordering_25runs.png")

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Lab 5 and Lab 6: C Functions, fork() and wait()</title>
<style>
  body {{ font-family: Arial, sans-serif; color: #222; background: #fff; max-width: 900px; margin: 32px auto; padding: 0 24px; line-height: 1.6; }}
  h1 {{ font-size: 1.8rem; border-bottom: 2px solid #222; padding-bottom: 8px; }}
  h2 {{ font-size: 1.3rem; border-bottom: 1px solid #ccc; padding-bottom: 5px; margin-top: 28px; }}
  h3 {{ font-size: 1.05rem; margin-top: 20px; }}
  code {{ font-family: Consolas, monospace; background: #f2f2f2; padding: 1px 4px; border-radius: 3px; }}
  table {{ width: 100%; border-collapse: collapse; margin: 16px 0; font-size: 14px; }}
  th, td {{ border: 1px solid #ccc; padding: 8px 10px; text-align: left; }}
  th {{ background: #f5f5f5; }}
  img {{ max-width: 100%; border: 1px solid #333; margin: 10px 0; background: #0c0c0c; }}
  .box {{ background: #f8f8f8; border: 1px solid #ddd; padding: 12px 16px; margin: 18px 0; }}
  @media print {{ body {{ max-width: 100%; margin: 0; padding: 14px; }} img {{ break-inside: avoid; }} }}
</style>
</head>
<body>
<h1>Lab 5 and Lab 6: C Functions, fork() and wait()</h1>
<p><strong>Module:</strong> ST5039CMD Programming and Operating Systems | <strong>Student:</strong> Sagar Patel (250415) | <strong>Lecturer:</strong> Rupak Rajbanshi | <strong>Date:</strong> 11 December 2026</p>

<div class="box">
  <h2 style="margin-top:0;border:none;padding:0;">Summary</h2>
  <table>
    <thead><tr><th>Program</th><th>Signature / Calls</th><th>Output</th><th>Notes</th></tr></thead>
    <tbody>
      <tr><td><code>type1.c</code></td><td><code>void print_something(void)</code></td><td><code>No arguments and No return!</code></td><td>No input, no return value.</td></tr>
      <tr><td><code>type2.c</code></td><td><code>int get_fixed_number(void)</code></td><td><code>Got: 42</code></td><td>No input, returns an int.</td></tr>
      <tr><td><code>type3.c</code></td><td><code>void print_sum(int a, int b)</code></td><td><code>Sum is: 8</code></td><td>Takes input, prints inside callee.</td></tr>
      <tr><td><code>type4.c</code></td><td><code>int add(int a, int b)</code></td><td><code>Result: 8</code></td><td>Takes input, returns result to caller.</td></tr>
      <tr><td><code>process_approach.c</code></td><td><code>fork()</code> x 3, <code>wait(NULL)</code> x 3</td><td>3 sums + parent last (25/25)</td><td>Order varied on WSL (21x 1-&gt;2-&gt;3, 3x 1-&gt;3-&gt;2, 1x 2-&gt;1-&gt;3).</td></tr>
    </tbody>
  </table>
</div>

<h2>Process Flow Diagram (Lab 6)</h2>
<img src="{diag}" alt="Process Pipeline Diagram" style="background:#fff;">

<h2>Lab 5 Outputs</h2>
<h3>Type 1 (type1.c)</h3><img src="{i1}" alt="Lab 5 Type 1">
<h3>Type 2 (type2.c)</h3><img src="{i2}" alt="Lab 5 Type 2">
<h3>Type 3 (type3.c)</h3><img src="{i3}" alt="Lab 5 Type 3">
<h3>Type 4 (type4.c)</h3><img src="{i4}" alt="Lab 5 Type 4">

<h2>Lab 6 Outputs</h2>
<h3>process_approach.c</h3><img src="{i5}" alt="Lab 6 process_approach">
<h3>process_approach_safe.c</h3><img src="{i6}" alt="Lab 6 safe version">
<h3>25-Run Order Check</h3><img src="{i7}" alt="Lab 6 25 runs">
</body></html>
"""

out_path = os.path.join(base_dir, "Lab_5_6_Documentation.html")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(html)
print(f"Generated {out_path} ({os.path.getsize(out_path):,} bytes)")
