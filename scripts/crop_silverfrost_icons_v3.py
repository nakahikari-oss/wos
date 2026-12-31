"""Round 3 - 修正圖 1/6 的 x 座標"""
from PIL import Image
import os

SRC_DIR = r'C:\Users\a9517\AppData\Local\Temp\claude\66ba8f254b6fb8f5\b3fe9361-aa74-4477-bee8-6e6165917d19\images'
OUT_DIR = r'C:\自用\其他備份\WOS\images\items'

TASKS = [
    # 華美銀貝寶箱 - 圖 1 Row1 Col2 中間
    ('1.png', (180, 50, 290, 170), 'silverbell-chest-exquisite.png'),
    # 銀貝 - 圖 6 Row1 Col2
    ('6.png', (140, 85, 240, 185), 'silverbell.png'),
    # 至尊銀貝寶箱 - 圖 6 Row1 Col3
    ('6.png', (255, 85, 355, 185), 'silverbell-chest-supreme.png'),
]

def main():
    for src_name, bbox, out_name in TASKS:
        src = os.path.join(SRC_DIR, src_name)
        img = Image.open(src)
        crop = img.crop(bbox)
        out = os.path.join(OUT_DIR, out_name)
        crop.save(out)
        print(f'OK: {src_name} -> {out_name} {crop.size}')

if __name__ == '__main__':
    main()
