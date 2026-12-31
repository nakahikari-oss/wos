"""
從 2027/01 銀霜商鋪截圖批次切出道具 icon。

來源截圖：C:\\Users\\a9517\\AppData\\Local\\Temp\\claude\\66ba8f254b6fb8f5\\b3fe9361-aa74-4477-bee8-6e6165917d19\\images\\
輸出：images/items/

每個 crop task 指定 (source image, bbox, output name)。
"""
from PIL import Image
import os

SRC_DIR = r'C:\Users\a9517\AppData\Local\Temp\claude\66ba8f254b6fb8f5\b3fe9361-aa74-4477-bee8-6e6165917d19\images'
OUT_DIR = r'C:\自用\其他備份\WOS\images\items'

# 每個 task: (source filename, (left, top, right, bottom), output filename)
TASKS = [
    # 秘銀（紫水晶）- 圖 45 底部中間卡片
    ('45.png', (160, 420, 345, 610), 'mithril.png'),
    # 神秘徽章 - 圖 37 底部中間 (黃色星星)
    ('37.png', (195, 295, 350, 450), 'mystery-badge.png'),
    # 寵物口糧袋 3000 - 圖 12 (2,3) 右下
    ('12.png', (575, 365, 715, 500), 'pet-food-bag.png'),
    # 寵物突破材料寶箱 - 圖 10 (2,1) 左下
    ('10.png', (55, 365, 195, 500), 'pet-breakthrough-chest.png'),
    # 火晶寶箱 - 圖 13 (1,2) 中上
    ('13.png', (315, 25, 455, 160), 'fire-crystal-chest.png'),
    # 1h 研究加速 - 圖 13 (2,2) 中下
    ('13.png', (315, 365, 455, 500), 'speedup-research-1h.png'),
    # 1h 訓練加速 - 圖 13 (2,3) 右下
    ('13.png', (575, 365, 715, 500), 'speedup-training-1h.png'),
    # 華美銀貝寶箱 - 圖 1 頂部中間道具（三個圖示中的第二個）
    ('1.png', (175, 15, 300, 140), 'silverbell-chest-exquisite.png'),
    # 至尊銀貝寶箱 - 圖 6（至尊銀貝寶箱說明）底部中間卡片
    ('6.png', (250, 445, 400, 605), 'silverbell-chest-supreme.png'),
    # 傳說通用裝飾物零件 - 圖 11 (2,2) 建造加速拼圖
    ('11.png', (315, 365, 455, 500), 'decoration-component.png'),
    # 傳說通用英雄碎片盒(紫色拼圖，自選) - 圖 10 (2,3) 右下 120 銀貝
    ('10.png', (575, 365, 715, 500), 'mythic-shard-box.png'),
]

def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    for src_name, bbox, out_name in TASKS:
        src = os.path.join(SRC_DIR, src_name)
        if not os.path.exists(src):
            print(f'MISS: {src_name} (source not found)')
            continue
        img = Image.open(src)
        crop = img.crop(bbox)
        out = os.path.join(OUT_DIR, out_name)
        crop.save(out)
        print(f'OK: {src_name} {img.size} -> {out_name} {crop.size}')

if __name__ == '__main__':
    main()
