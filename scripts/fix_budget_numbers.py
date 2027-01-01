"""修正預算速查表、S/A 全收段落的錯誤數字。"""
from pathlib import Path

FILE = Path(r"C:\自用\其他備份\WOS\articles\silverfrost-shop.html")

# 1. 替換攻略四 h3「關於 S 級／A 級道具的限購上限」區塊
OLD_SECTION4_H3 = '''<h3>關於 S 級／A 級道具的「限購上限」</h3>

        <p>這一期 S 級道具有三項：火晶熱門特價（限購 5）、火晶常規款（限購 50）、通用光影卡(限購 3)。<strong>反過來想：把所有想收的道具買滿，總共需要多少銀貝，再看自己要花多少錢</strong>。</p>

        <p>S 級（倍率 3× 以上）全部買滿的銀貝需求：</p>

        <ul>
          <li>火晶熱門 5 × 30 ＝ 150 銀貝</li>
          <li>火晶常規 50 × 10 ＝ 500 銀貝</li>
          <li>通用光影卡 3 × 120 ＝ 360 銀貝</li>
          <li><strong>S 級合計：1,010 銀貝</strong>（曙光 Pass $20 給 250 銀貝 ＋ 五天買 $1 禮包補 ＝ S 級全收 ≈ $25）</li>
        </ul>

        <p>A 級（倍率 2.0～2.7×）全部買滿的銀貝需求：</p>

        <ul>
          <li>秘銀 25 × 40 ＝ 1,000 銀貝</li>
          <li>強韌合金 100 × 10 ＝ 1,000 銀貝</li>
          <li>拋光液 100 × 10 ＝ 1,000 銀貝</li>
          <li>寶石秘典 80 × 20 ＝ 1,600 銀貝</li>
          <li>神秘徽章 30 × 10 ＝ 300 銀貝</li>
          <li>寵物口糧袋 50 × 10 ＝ 500 銀貝</li>
          <li>1 小時研究／訓練加速 50+50 × 10 ＝ 1,000 銀貝</li>
          <li><strong>A 級合計：6,400 銀貝</strong></li>
        </ul>

        <p><strong>S+A 全收合計：7,410 銀貝</strong>——扣掉免費 125 ＋ 兩個 Pass 共 300 銀貝，純課禮包要補 ~6,985 銀貝。從最便宜的檔位開始買，大約是 <strong>$80~$100（禮包）＋ $25（兩 Pass）＝ $105~$125 USD</strong>。這 $125 大約買到 <strong>$1,200+ USD</strong> 的常規管道等值道具。</p>

        <p><strong>B 級全部買滿還要再 13,150 銀貝</strong>——加起來 S+A+B 共 20,560 銀貝。<strong>整場禮包天花板是 34,232 銀貝（因為 $100 檔每日限購 5 包 × 5 天 = 25 包獨大）</strong>，所以就算 S+A+B+C 全收也還在上限內，只是要付 $870+ 美金。</p>

        <div class="tip-box">
          <strong>比例尺（五檔預算）：</strong>
          <br>• <strong>S 全收 ≈ $25</strong>（兩 Pass ＋ 五天小額禮包）：1,010 銀貝，火晶 ×75 ＋ 通用光影卡 ×3 搞定
          <br>• <strong>S+A 全收 ≈ $125</strong>：7,410 銀貝，主要戰力養成材料全收
          <br>• <strong>S+A+B 全收 ≈ $870</strong>：20,560 銀貝，重課才碰得到
          <br>• <strong>禮包天花板 ≈ $2,965（含 Pass $25）</strong>：34,232 銀貝，S+A+B+C 全收還有餘
          <br>• 小額玩家（$5~$25）優先 Pass + S 級火晶＋光影卡，剩下的銀貝補 A 級的寶石秘典與秘銀
        </div>'''

NEW_SECTION4_H3 = '''<h3>關於 S 級／A 級道具的「限購上限」</h3>

        <p>這一期 S 級道具有三項：火晶熱門特價（限購 5）、火晶常規款（限購 50）、通用光影卡（限購 3）。<strong>反過來想：把所有想收的道具買滿，總共需要多少銀貝，再看自己要花多少錢</strong>。</p>

        <p>S 級（倍率 3× 以上）全部買滿的銀貝需求：</p>

        <ul>
          <li>火晶熱門 5 × 30 ＝ 150 銀貝</li>
          <li>火晶常規 50 × 10 ＝ 500 銀貝</li>
          <li>通用光影卡 3 × 120 ＝ 360 銀貝</li>
          <li><strong>S 級合計：1,010 銀貝</strong></li>
        </ul>

        <p>A 級（倍率 2.0～2.7×）全部買滿的銀貝需求：</p>

        <ul>
          <li>秘銀 25 × 40 ＝ 1,000 銀貝</li>
          <li>強韌合金 100 × 10 ＝ 1,000 銀貝</li>
          <li>拋光液 100 × 10 ＝ 1,000 銀貝</li>
          <li>寶石秘典 80 × 20 ＝ 1,600 銀貝</li>
          <li>神秘徽章 30 × 10 ＝ 300 銀貝</li>
          <li>寵物口糧袋 50 × 10 ＝ 500 銀貝</li>
          <li>1 小時研究／訓練加速 50+50 × 10 ＝ 1,000 銀貝</li>
          <li><strong>A 級合計：6,400 銀貝</strong></li>
        </ul>

        <p>轉換成美金預算（用計算機演算，從最便宜的 $1/$2 禮包開始疊）：</p>

        <ul>
          <li><strong>S 級全收（1,010 銀貝）</strong>：兩個 Pass $25 ＋ 禮包 $35（五天 $1/$2/$5 都買）＝ <strong>~$60 USD</strong></li>
          <li><strong>S+A 全收（7,410 銀貝）</strong>：兩個 Pass $25 ＋ 禮包 $640（小檔五天全滿 ＋ $100 ×2 包）＝ <strong>~$665 USD</strong>，大約買到 $1,400+ USD 常規管道等值道具</li>
          <li><strong>S+A+B 全收（20,560 銀貝）</strong>：兩個 Pass $25 ＋ 禮包 $1,835（再加 $100 ×13 包）＝ <strong>~$1,860 USD</strong>，重課玩家才會碰到</li>
          <li><strong>禮包天花板（34,232 銀貝）</strong>：五天每檔全滿 ＋ 兩 Pass ＝ <strong>$2,965 USD</strong>，S+A+B+C+大部分外觀全收</li>
        </ul>

        <div class="tip-box">
          <strong>為什麼 S 級全收要 $60 而不是 $25？</strong>
          <br>兩個 Pass 總共給 500 銀貝（含破曉翻倍每日任務多拿的），加無課免費 125 ＝ 625 銀貝，還差 S 級 1,010 的 385 銀貝。從 $1/$2/$5 小額補，還要 $35 禮包才夠。<strong>純 $25 買 Pass 只夠買光影卡 ×3（360 銀貝）＋ 部分火晶</strong>，沒辦法 S 級全收。
          <br><br><strong>小額玩家（$5~$25）怎麼選：</strong>優先曙光 Pass $20（光 200 顆寶石秘典就值 $406），然後銀貝撥去買 S 級裡最穩的通用光影卡 ×3 跟火晶熱門，剩下給 A 級的秘典和秘銀。
        </div>'''

# 2. 替換攻略七速查表
OLD_T7 = '''            <tr>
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

NEW_T7 = '''            <tr>
              <td class="num">$0</td>
              <td>每日任務全做、領免費銀貝禮包</td>
              <td>125 銀貝 ＝ 約 12 包 S 級火晶常規，或 3 瓶寶石秘典。沒辦法買通用光影卡（1 張就 120 銀貝）。</td>
            </tr>
            <tr>
              <td class="num">$5</td>
              <td><strong>破曉韻律 Pass</strong> 單買</td>
              <td>+125 銀貝（Pass 50 ＋ 翻倍多 75）＝ 總 250。再加 2% 防頭像框 ＋ 1,500 鑽</td>
            </tr>
            <tr>
              <td class="num">$20</td>
              <td><strong>曙光交響 Pass</strong>（必買）</td>
              <td>+250 銀貝 ＋ 200 寶石秘典（光這個就值 $406）＋ 其他 $64，共 $470 價值</td>
            </tr>
            <tr>
              <td class="num">$25</td>
              <td>兩個 Pass 都買</td>
              <td>~500 銀貝（Pass 300 ＋ 翻倍 75 ＋ 免費 125）＝ 夠買光影卡 ×3（360 銀貝）＋ 部分 S 火晶</td>
            </tr>
            <tr>
              <td class="num"><strong>$60</strong></td>
              <td>兩 Pass ＋ 五天買 $1+$2+$5</td>
              <td><strong>~1,130 銀貝 ＝ S 級全收</strong>（火晶熱門 ×5 + 火晶常規 ×50 + 通用光影卡 ×3）</td>
            </tr>
            <tr>
              <td class="num">$200</td>
              <td>+ $10 + $20 ×5 天</td>
              <td>~3,000 銀貝 ＝ S 級全收 ＋ A 級半部分（神秘徽章、口糧袋、加速先收）</td>
            </tr>
            <tr>
              <td class="num">$450</td>
              <td>+ $50 ×5 天</td>
              <td>~5,700 銀貝 ＝ S 級 ＋ A 級大多數</td>
            </tr>
            <tr>
              <td class="num"><strong>$665</strong></td>
              <td>+ $100 ×2 包</td>
              <td><strong>~8,100 銀貝 ＝ S+A 全收</strong>（約值 $1,400 常規管道等值道具）</td>
            </tr>
            <tr>
              <td class="num">$1,860</td>
              <td>+ $100 ×13 包</td>
              <td><strong>~21,000 銀貝 ＝ S+A+B 全收</strong>（含寶石書、英雄裝備大包、傳說英雄裝備箱等）</td>
            </tr>
            <tr>
              <td class="num">$2,965</td>
              <td>五天全檔全滿（$100 每天 5 包）</td>
              <td><strong>34,232 銀貝（天花板）</strong>＝ S+A+B+C 全收 ＋ 大部分外觀類</td>
            </tr>'''

# 3. 替換速查表下方 tip-box
OLD_TIP = '''        <div class="tip-box">
          <strong>最推薦的做法：$25（兩個 Pass ＋ 五天買 $1 小額）</strong>——這是「少量投資拿爆量回報」的甜蜜點。音符做滿吃到金琴 Pass 的 200 寶石秘典就值 $406 USD，加上 S 級火晶全收和通用光影卡 ×3（相當於 $60 相片碎片），整場的 CP 值超過 20 倍。想更多就一路往 $125 / $300 / $870 往上加。
          <br><br><strong>最聰明的做法：知道自己要收什麼就好</strong>——不同玩家養成重點不同。想刷戰力集中火晶和強韌合金，想抽英雄光環重壓通用光影卡，想推裝備升星拿秘銀和寶石秘典。開「🧮 購物規劃器」勾一勾就會告訴你每天要刷多少錢。
        </div>'''

NEW_TIP = '''        <div class="tip-box">
          <strong>最推薦的做法：$60（兩 Pass ＋ 五天 $1/$2/$5 都買）</strong>——這是「少量投資拿爆量回報」的甜蜜點。音符做滿吃到金琴 Pass 的 200 寶石秘典就值 $406 USD，加上 S 級火晶全收（$60 價值）和通用光影卡 ×3（$60 相片碎片），$60 美金換到 $500+ 常規管道等值，整場 CP 值約 8 倍。想更多就往 $200 / $665（S+A 全收）加。
          <br><br><strong>最聰明的做法：知道自己要收什麼就好</strong>——不同玩家養成重點不同。想刷戰力集中火晶和強韌合金，想抽英雄光環重壓通用光影卡，想推裝備升星拿秘銀和寶石秘典。開「🧮 購物規劃器」勾一勾就會告訴你每天要刷多少錢。
        </div>'''

content = FILE.read_text(encoding='utf-8')
for old, new, label in [
    (OLD_SECTION4_H3, NEW_SECTION4_H3, 'section 4 h3 (S/A budget)'),
    (OLD_T7, NEW_T7, 'section 7 budget table'),
    (OLD_TIP, NEW_TIP, 'section 7 tip-box'),
]:
    if old not in content:
        print(f"✗ NOT FOUND: {label}")
        # 印出開頭幾個字來診斷
        snippet = old[:80]
        idx = content.find(snippet)
        print(f"  first 80 chars idx: {idx}")
        continue
    content = content.replace(old, new, 1)
    print(f"✓ Replaced: {label}")

FILE.write_text(content, encoding='utf-8')
print("done")
