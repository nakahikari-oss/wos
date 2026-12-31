"""把克菈莉絲核對過的截圖從 temp 複製到 images/items/，用正確檔名。"""
from pathlib import Path
from PIL import Image

TEMP = Path(r"C:\Users\a9517\AppData\Local\Temp\claude\66ba8f254b6fb8f5\b3fe9361-aa74-4477-bee8-6e6165917d19\images")
OUT = Path(r"C:\自用\其他備份\WOS\images\items")

MAP = {
    "51.png": "wild-sigil-advanced.png",        # 高級野性印記
    "52.png": "pet-breakthrough-chest.png",     # 寵物突破材料客製化箱子 ×4（覆蓋舊的錯誤切圖）
    "53.png": "mithril.png",                    # 秘銀
    "54.png": "mystery-badge.png",              # 神秘徽章
    "55.png": "pet-food-bag.png",               # 寵物口糧袋 3000
    "57.png": "fire-crystal.png",               # 火晶 20
    "58.png": "speedup-research-1h.png",        # 1h 研究加速
    "61.png": "island-decor-leap.png",          # 晨曦島裝飾物：騰躍
    "62.png": "speedup-training-1h.png",        # 1h 訓練加速
    "63.png": "decoration-component.png",       # 傳說通用裝飾物零件
    "64.png": "photo-card.png",                 # 通用光影卡
    "66.png": "silverbell-chest-exquisite.png", # 華美銀貝寶箱
    "67.png": "silverbell-chest-supreme.png",   # 至尊銀貝寶箱
    "68.png": "silverbell.png",                 # 銀貝
    "69.png": "new-year-point.png",             # 新年積分
}

for src_name, dst_name in MAP.items():
    src = TEMP / src_name
    dst = OUT / dst_name
    if not src.exists():
        print(f"SKIP: {src_name} not found")
        continue
    img = Image.open(src)
    img.save(dst)
    print(f"{src_name:>8}  ->  {dst_name}  ({img.size[0]}x{img.size[1]})")

print("\n完成")
