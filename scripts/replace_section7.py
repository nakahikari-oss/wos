"""替換攻略七預算速查表、tip-box 以及 planner 按鈕描述。"""
from pathlib import Path

FILE = Path(r"C:\自用\其他備份\WOS\articles\silverfrost-shop.html")

# 1. 替換攻略七速查表 tbody
OLD_T7 = '''            <tr>
              <td class="num">$0</td>
              <td>每日任務全做、領免費銀貝禮包</td>
              <td>125 銀貝，大約夠 12 包 S 級火晶常規，或者 3 瓶寶石秘典</td>
            </tr>
            <tr>
              <td class="num">$5</td>
              <td><strong>破曉韻律 Pass</strong> 單買</td>
              <td>50 銀貝 ＋ 每日任務翻倍（多 75 銀貝）＋ 防 +2% 頭像框 ＋ 1,500 鑽</td>
            </tr>
            <tr>
              <td class="num">$20</td>
              <td><strong>曙光交響 Pass</strong>（必買）</td>
              <td>250 銀貝 ＋ 200 寶石秘典（光這個就值 $406）＋ 其他 $64，共 $470 價值</td>
            </tr>
            <tr>
              <td class="num">$25</td>
              <td>兩個 Pass 都買</td>
              <td>500 銀貝 ＋ 寶石秘典 200 ＋ 防 +2% 頭像框 ＋ 1,500/6,000 鑽</td>
            </tr>
            <tr>
              <td class="num">$40</td>
              <td>兩 Pass ＋ 五天每天買 $1+$2 小額禮包</td>
              <td>818 銀貝 ＋ Pass 全部 ＝ 夠買 S 級全收 650 ＋ A 級一兩樣</td>
            </tr>
            <tr>
              <td class="num">$90</td>
              <td>兩 Pass ＋ 五天每天 $1+$2+$5+$10 禮包</td>
              <td>1,848 銀貝 ＋ Pass ＝ S 級全收 ＋ A 級大部分</td>
            </tr>
            <tr>
              <td class="num">$190</td>
              <td>加碼 $20 稀有禮包五天</td>
              <td>2,984 銀貝 ＋ Pass ＝ S＋A 五成左右</td>
            </tr>
            <tr>
              <td class="num">$300+</td>
              <td>重課：加買 $50/$100 檔位湊 S+A 全收</td>
              <td>7,050+ 銀貝 ＝ S＋A 全收，約值 $1,400 常規管道</td>
            </tr>'''

NEW_T7 = '''            <tr>
              <td class="num">$0</td>
              <td>每日任務全做、領免費銀貝禮包</td>
              <td>125 銀貝 ＝ 12 包 S 級火晶常規，或 3 瓶寶石秘典。買不到通用光影卡。</td>
            </tr>
            <tr>
              <td class="num">$5</td>
              <td><strong>破曉韻律 Pass</strong> 單買</td>
              <td>50 銀貝 ＋ 每日任務翻倍（多 75 銀貝）＋ 防 +2% 頭像框 ＋ 1,500 鑽</td>
            </tr>
            <tr>
              <td class="num">$20</td>
              <td><strong>曙光交響 Pass</strong>（必買）</td>
              <td>250 銀貝 ＋ 200 寶石秘典（光這個就值 $406）＋ 其他 $64，共 $470 價值</td>
            </tr>
            <tr>
              <td class="num">$25</td>
              <td>兩個 Pass 都買 ＋ 五天買 $1 小額</td>
              <td>~800 銀貝 ＋ Pass 全部 ＝ <strong>S 級全收（火晶 ×75 ＋ 通用光影卡 ×3）</strong></td>
            </tr>
            <tr>
              <td class="num">$50</td>
              <td>兩 Pass ＋ 五天每天買 $1+$2+$5</td>
              <td>~1,050 銀貝 + Pass ＝ S 級全收 ＋ 開始買 A 級的小項（神秘徽章/寵物口糧袋/加速）</td>
            </tr>
            <tr>
              <td class="num">$125</td>
              <td>兩 Pass ＋ 五天每天 $1~$20 禮包都買</td>
              <td>~3,000 銀貝 ＋ Pass ＝ <strong>S＋A 全收</strong>（約值 $1,200 常規管道）</td>
            </tr>
            <tr>
              <td class="num">$300+</td>
              <td>加碼 $50 五天 ＋ $100 幾包</td>
              <td>S＋A 全收 ＋ B 級 50%（寶石書、英雄裝備幸運寶箱大包等）</td>
            </tr>
            <tr>
              <td class="num">$870+</td>
              <td>重課：$100 ×25 包填滿 B 級所有限購</td>
              <td>S＋A＋B 全收 20,560 銀貝，約值 $4,000+ 常規管道</td>
            </tr>'''

# 2. 替換速查表下方 tip-box
OLD_TIP = '''        <div class="tip-box">
          <strong>最推薦的做法：$40（兩個 Pass ＋ 五天小額禮包 $1+$2）</strong>——這是「少量投資拿爆量回報」的甜蜜點。只要音符做滿吃到金琴 Pass 的 200 寶石秘典，光 Pass 的 CP 值就超過十倍了；加上 S 級火晶兩項可以全收，小額最省。想再多課就依預算往 $90 / $190 加，$300 以上才會碰 S+A 全收。
        </div>'''

NEW_TIP = '''        <div class="tip-box">
          <strong>最推薦的做法：$25（兩個 Pass ＋ 五天買 $1 小額）</strong>——這是「少量投資拿爆量回報」的甜蜜點。音符做滿吃到金琴 Pass 的 200 寶石秘典就值 $406 USD，加上 S 級火晶全收和通用光影卡 ×3（相當於 $60 相片碎片），整場的 CP 值超過 20 倍。想更多就一路往 $125 / $300 / $870 往上加。
          <br><br><strong>最聰明的做法：知道自己要收什麼就好</strong>——不同玩家養成重點不同。想刷戰力集中火晶和強韌合金，想抽英雄光環重壓通用光影卡，想推裝備升星拿秘銀和寶石秘典。開「🧮 購物規劃器」勾一勾就會告訴你每天要刷多少錢。
        </div>'''

# 3. 替換 planner 導言（$100 檔每天 5 包的修正）
OLD_PLANNER_INTRO = '''<p>勾選要收的道具與數量、選要不要買兩個 Pass，自動算出<strong>最省的課金方案</strong>：該買哪幾檔禮包、每天買什麼、新年積分進度條能解鎖到哪一階。本工具只試算銀貝需求與禮包組合，不包含收集所需的時間安排——每日限購的禮包每天只能買 1 包，所以要收齊得分五天買。</p>'''

NEW_PLANNER_INTRO = '''<p>勾選要收的道具與數量、選要不要買兩個 Pass，自動算出<strong>最省的課金方案</strong>：該買哪幾檔禮包、每天買什麼、新年積分進度條能解鎖到哪一階。<strong>傳說 $100 禮包每日限購 5 包</strong>，其他六檔都是每日限購 1 包，所以想湊大量銀貝的話 $100 檔位會是主力。</p>'''

# 4. 替換 preset 按鈕描述
OLD_PRESETS = '''<button class="plan-preset-btn" data-preset="sOnly">只收 S（3×+，兩個火晶）</button>
            <button class="plan-preset-btn" data-preset="sAndA">S＋A（2×+，10 項）</button>
            <button class="plan-preset-btn" data-preset="sAndAB">S＋A＋B（1×+，含寶石書、傳說英雄裝備）</button>
            <button class="plan-preset-btn" data-preset="allLimit">全部買到上限（不含 CP&lt;1 的箱子）</button>'''

NEW_PRESETS = '''<button class="plan-preset-btn" data-preset="sOnly">只收 S（3×+，兩火晶＋光影卡）</button>
            <button class="plan-preset-btn" data-preset="sAndA">S＋A（2×+，11 項）</button>
            <button class="plan-preset-btn" data-preset="sAndAB">S＋A＋B（1×+，含寶石書、英雄裝備大包）</button>
            <button class="plan-preset-btn" data-preset="allLimit">全部買到上限</button>'''

content = FILE.read_text(encoding='utf-8')
for old, new, label in [
    (OLD_T7, NEW_T7, 'section7 table'),
    (OLD_TIP, NEW_TIP, 'section7 tip-box'),
    (OLD_PLANNER_INTRO, NEW_PLANNER_INTRO, 'planner intro'),
    (OLD_PRESETS, NEW_PRESETS, 'preset buttons'),
]:
    if old not in content:
        print(f"✗ NOT FOUND: {label}")
        continue
    content = content.replace(old, new, 1)
    print(f"✓ Replaced: {label}")

FILE.write_text(content, encoding='utf-8')
print("done")
