"""替換攻略四的 S/A 全收預算段落。"""
from pathlib import Path

FILE = Path(r"C:\自用\其他備份\WOS\articles\silverfrost-shop.html")
START_MARK = '<h3>關於 S 級／A 級道具的「限購上限」</h3>'
END_MARK = '<h2>五、新年積分'

NEW_SECTION = '''<h3>關於 S 級／A 級道具的「限購上限」</h3>

        <p>這一期 S 級道具有三項：火晶熱門特價（限購 5）、火晶常規款（限購 50）、通用光影卡（限購 3）。<strong>反過來想：把所有想收的道具買滿，總共需要多少銀貝，再看自己要花多少錢</strong>。</p>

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
        </div>

        '''

content = FILE.read_text(encoding='utf-8')
start = content.find(START_MARK)
end = content.find(END_MARK, start)
assert start != -1 and end != -1, f"Markers not found: start={start}, end={end}"
new_content = content[:start] + NEW_SECTION + content[end:]
FILE.write_text(new_content, encoding='utf-8')
print(f"Replaced {end-start} chars with {len(NEW_SECTION)} chars.")
