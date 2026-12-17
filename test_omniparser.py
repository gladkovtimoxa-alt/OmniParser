# -*- coding: utf-8 -*-
"""Проверка OmniParser: скриншот десктопа -> структурированные элементы GUI."""
import base64, io, json, os, sys, time

ROOT = os.path.dirname(os.path.abspath(__file__))
os.chdir(ROOT)
sys.path.insert(0, ROOT)

from PIL import Image
import numpy as np

IMG = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "test_screenshot.png")

t0 = time.time()
from util.omniparser import Omniparser
config = {
    "som_model_path": None,  # auto -> weights/icon_detect_v3/model.pt
    "caption_model_name": "florence2",
    "caption_model_path": os.path.join(ROOT, "weights", "icon_caption_florence"),
    "BOX_TRESHOLD": 0.05,
}
parser = Omniparser(config)
print(f"[init] {time.time()-t0:.1f}s", flush=True)

with open(IMG, "rb") as f:
    b64 = base64.b64encode(f.read()).decode()

t1 = time.time()
dino_img, parsed = parser.parse(b64)
print(f"[parse] {time.time()-t1:.1f}s, elements: {len(parsed)}", flush=True)

# аннотированное изображение (get_som_labeled_img возвращает base64-строку PNG)
img = dino_img
if isinstance(img, str):
    img = Image.open(io.BytesIO(base64.b64decode(img)))
elif isinstance(img, np.ndarray):
    img = Image.fromarray(img)
img.save(os.path.join(ROOT, "parsed_annotated.png"))

# элементы в JSON
with open(os.path.join(ROOT, "parsed_elements.json"), "w", encoding="utf-8") as f:
    json.dump(parsed, f, ensure_ascii=False, indent=1)

print(f"[saved] parsed_annotated.png + parsed_elements.json ({len(parsed)} elements)")
for item in parsed[:12]:
    if isinstance(item, dict):
        print("  ", {k: (str(v)[:60]) for k, v in item.items()})
    else:
        print("  ", str(item)[:120])
