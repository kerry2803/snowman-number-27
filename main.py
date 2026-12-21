import base64, os
from pathlib import Path
here = Path(__file__).resolve().parent
data = "".join((here / f"data{i}.txt").read_text().strip() for i in range(5))
out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "output")
out_dir.mkdir(parents=True, exist_ok=True)
out = out_dir / "entry.jpg"
out.write_bytes(base64.b64decode(data))
assert out.stat().st_size > 10000
assert out.read_bytes()[:2] == b"\xff\xd8"  # JPEG magic, read-back guard
print(out)
