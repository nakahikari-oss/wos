"""
銀霜 icon 切圖 - Round 2 修正版

修正 Round 1 的錯誤：
- mithril, mystery-badge 切到相鄰 cell
- silverbell-chest-exquisite 切偏
- silverbell-chest-supreme bbox 超出
- decoration-component 切到秘銀

加補：
- new-year-point（新年積分）
- silverbell（銀貝本身）

優化：pet-breakthrough-chest 去掉「推薦」標籤
"""
from PIL import Image
import os

SRC_DIR = r'C:\Users\a9517\AppData\Local\Temp\claude\66ba8f254b6fb8f5\b3fe9361-aa74-4477-bee8-6e6165917d19\images'
OUT_DIR = r'C:\自用\其他備份\WOS\images\items'

TASKS = [
    # 秘銀（紫水晶）- 圖 45 中間卡片
    ('45.png', (170, 275, 340, 450), 'mithril.png'),
    # 神秘徽章 - 圖 10 (2,2) 中下
    ('10.png', (335, 410, 470, 540), 'mystery-badge.png'),
    # 傳說通用裝飾物零件（橘拼圖含房屋）- 圖 11 (1,2)
    ('11.png', (320, 45, 460, 175), 'decoration-component.png'),
    # 華美銀貝寶箱 - 圖 1 中間(橘框灰寶箱)
    ('1.png', (165, 55, 260, 155), 'silverbell-chest-exquisite.png'),
    # 至尊銀貝寶箱 - 圖 6 第 3 格(金色華麗寶箱)
    ('6.png', (200, 90, 300, 185), 'silverbell-chest-supreme.png'),
    # 新年積分 - 圖 11 (2,3) 橘色捲軸
    ('11.png', (580, 370, 720, 495), 'new-year-point.png'),
    # 銀貝 - 圖 6 第 2 格(銀灰色貝殼)
    ('6.png', (115, 90, 200, 185), 'silverbell.png'),
    # 寵物突破材料寶箱 - 圖 10 (2,1) 稍收緊避開「推薦」
    ('10.png', (85, 420, 210, 540), 'pet-breakthrough-chest.png'),
]

def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    for src_name, bbox, out_name in TASKS:
        src = os.path.join(SRC_DIR, src_name)
        img = Image.open(src)
        crop = img.crop(bbox)
        out = os.path.join(OUT_DIR, out_name)
        crop.save(out)
        print(f'OK: {src_name} -> {out_name} {crop.size}')

if __name__ == '__main__':
    main()
