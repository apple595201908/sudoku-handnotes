# 數獨解題手寫筆記

**Sudoku Handwritten Solving Notes**

一本專為手機閱讀設計的繁體中文標準九宮格數獨教材。從基本候選數、唯一位置，到魚形、翼形、交替推理鏈、近鎖定集合及全盤推理，循序解釋每次填數或刪除候選的理由。

- 教材原版網站：[數獨解題手寫筆記](https://sudoku-handnotes.yoyo50582.chatgpt.site)
- GitHub Pages 預定網址：[GitHub Pages](https://apple595201908.github.io/sudoku-handnotes/)
- 內容版本：2026-12-23（經驗算的 143 頁版本）

## 專案目標

- 讓初學者理解每一步為何必然成立，建立排、欄、宮及候選數的概念。
- 以完整盤面示範技巧，先觀察、再展開逐步推理。
- 進階技巧同時介紹適用條件、刪除目標、反例與常見誤判。
- 透過完整解題和獨立練習，將單一技巧運用於實際盤面。
- 手機直式閱讀、可縮放、免登入；保留手寫筆記的版面和色彩。

## 教材內容

| 內容 | 數量 |
| --- | ---: |
| 全站頁數 | 143 |
| 技巧專題 | 48 |
| 含數獨盤面的頁面 | 78 |
| 完整實戰題 | 2（45 步與 25 步） |
| 獨立練習 | 6 |
| 標準盤面規格 | 9 × 9 |

教材重複使用部分盤面，方便比較不同技巧。78 個盤面是出現的盤面數量，並非 78 道互異的題目。

### 章節索引

| 章節 | 主題 | 頁碼 |
| --- | --- | --- |
| 閱讀基礎 | 座標、候選數、計數原理、強弱關係、證明方法 | 2–6 |
| 01 | 初學：從空格看到唯一位置 | 7–17 |
| 02 | 交集與集合：用位置換資訊 | 18–34 |
| 03 | 魚形：數排數，也數欄數 | 35–51 |
| 04 | 單數推理：從兩個位置接成鏈 | 52–64 |
| 05 | 翼形與多數鏈：同一格也能轉彎 | 65–83 |
| 06 | 進階計數：差一個數就鎖定 | 84–94 |
| 07 | 唯一解：先說清楚額外前提 | 95–105 |
| 08 | 全盤推演：把分支寫成證明 | 106–110 |
| 09 | 完整解題：一題到底 | 111–128 |
| 10 | 六題獨立練習 | 129–141 |
| 延伸閱讀 | 原始教材及字型來源 | 142–143 |

### 全部 48 種技巧

| 編號 | 中文名稱 | 英文名稱 | 看盤頁 |
| ---: | --- | --- | ---: |
| 01 | 剩一格怎麼填 | Full House | 8 |
| 02 | 一格的候選數 | Pencil Marks | 10 |
| 03 | 只剩一個候選 | Naked Single | 12 |
| 04 | 一個數只剩一個家 | Hidden Single | 14 |
| 05 | 交叉掃描法 | Crosshatching | 16 |
| 06 | 宮指向一排 | Pointing Triple | 19 |
| 07 | 一排反鎖一宮 | Claiming Pair | 21 |
| 08 | 顯性數對 | Naked Pair | 23 |
| 09 | 隱性數對 | Hidden Pair | 25 |
| 10 | 顯性三數組 | Naked Triple | 27 |
| 11 | 隱性三數組 | Hidden Triple | 29 |
| 12 | 顯性四數組 | Naked Quadruple | 31 |
| 13 | 隱性四數組 | Hidden Quadruple | 33 |
| 14 | 矩形魚 | X-Wing | 36 |
| 15 | 劍魚 | Swordfish | 38 |
| 16 | 水母魚 | Jellyfish | 40 |
| 17 | 有鰭矩形魚 | Finned X-Wing | 42 |
| 18 | 缺角有鰭魚 | Sashimi X-Wing | 44 |
| 19 | 有鰭劍魚 | Finned Swordfish | 46 |
| 20 | 有鰭水母魚 | Finned Jellyfish | 48 |
| 21 | 宮也能組成魚 | Franken Swordfish | 50 |
| 22 | 摩天樓 | Skyscraper | 53 |
| 23 | 雙線風箏 | Two-String Kite | 55 |
| 24 | 空矩形 | Empty Rectangle | 57 |
| 25 | 單一數字鏈 | X-Chain | 59 |
| 26 | 雙色夾擊 | Simple Coloring · Trap | 61 |
| 27 | 同色矛盾 | Simple Coloring · Wrap | 63 |
| 28 | 雙值翼 | XY-Wing | 66 |
| 29 | 三值翼 | XYZ-Wing | 68 |
| 30 | 相同數對接橋 | W-Wing | 70 |
| 31 | 雙值格接力 | XY-Chain | 72 |
| 32 | 交替推理鏈一型 | AIC Type 1 | 74 |
| 33 | 交替推理鏈二型 | AIC Type 2 | 76 |
| 34 | 連續交替環 | Continuous Nice Loop | 78 |
| 35 | 不連續環與反證 | Discontinuous Nice Loop | 80 |
| 36 | 多數字染色 | 3D Medusa | 82 |
| 37 | 四數翼 | WXYZ-Wing | 85 |
| 38 | 近鎖定集合 | ALS-XZ | 87 |
| 39 | 近鎖定集合接力 | ALS-XY-Wing | 89 |
| 40 | 死亡花朵 | Death Blossom | 91 |
| 41 | 宮線雙集合 | Sue de Coq | 93 |
| 42 | 唯一矩形一型 | Unique Rectangle 1 | 96 |
| 43 | 唯一矩形二型 | Unique Rectangle 2 | 98 |
| 44 | 唯一矩形三型 | Unique Rectangle 3 | 100 |
| 45 | 唯一矩形四型 | Unique Rectangle 4 | 102 |
| 46 | 全盤雙值加一 | BUG + 1 | 104 |
| 47 | 動態推理網 | Dynamic Forcing Net | 107 |
| 48 | 單數模板疊合 | Pattern Overlay | 109 |

各技巧的看盤頁之後緊接推理頁。可在網站網址後加上 `#p74` 等頁面錨點，直接前往指定頁。

## 閱讀方法

1. 先在目錄選取程度適合的章節。
2. 盤面由上往下以 A–I 表示橫排，由左往右以 1–9 表示直欄。例如 F4 為第六排、第四欄。
3. 大字代表已填數字，小字代表尚未排除的候選數。
4. 青綠色區域為主要線索，淡紅色區域及紅色候選數為本步刪除目標。
5. 遮住提示，自己找出一步理由，再閱讀下一頁的完整推理。
6. 每次填入數字或移除候選後，重新檢查單格唯一、單位唯一及其他簡單技巧。
7. 第七章的唯一矩形及 BUG + 1 仰賴唯一解保證；若題目尚未確認唯一解，不應直接套用。

## 技術架構

- **HTML5**：單一入口 `index.html`，使用語意化 section 與頁面錨點。
- **CSS**：響應式版面、直式 1:2 頁面比例、最大內容寬度 560px、列印分頁樣式。
- **內嵌 SVG**：保留手寫文字、候選小字、格線、標記及原版版面，縮放時仍保持向量清晰度。
- **本地 WOFF 字型**：使用芫荽與 DejaVu Sans Condensed，無須從外部字型服務載入。
- **靜態部署**：不需要 Node.js、前端打包器、後端、資料庫、API 金鑰或登入。所有教材檔案都在同一專案目錄。
- 本網站是閱讀教材，沒有內建互動填格、進度同步或即時出題功能。

### 專案結構

```text
sudoku-handnotes/
├── index.html            # 完整 143 頁教材與導覽
├── hand.woff             # 繁體中文手寫字型
├── num.woff              # 盤面數字字型
├── bold.woff             # 粗體數字字型
├── OFL.txt               # 芫荽字型授權
├── DejaVu.txt            # DejaVu 字型授權資訊
├── .nojekyll             # GitHub Pages 直接提供靜態檔案
├── .gitignore
├── README.md
└── tests/
    ├── requirements.txt
    ├── read.py
    ├── audit.py          # 盤面、解與候選數驗算
    ├── steps.py          # 完整解題步驟及練習轉換驗證
    └── logic.py          # 進階推理條件檢查
```

## 本機執行

下載或 clone 本專案：

```bash
git clone https://github.com/apple595201908/sudoku-handnotes.git
cd sudoku-handnotes
python3 -m http.server 8000
```

在瀏覽器開啟 [http://localhost:8000](http://localhost:8000)。亦可直接開啟 `index.html` 閱讀教材。

## GitHub Pages 部署

本專案已採用適合 GitHub Pages 的純靜態檔案結構，資源網址相對於 HTML 根目錄，支援專案子路徑。

1. 將專案內容推送至個人 GitHub 公開 repository 的 `main` 分支。
2. 開啟 repository 的 Settings → Pages。
3. 在 Build and deployment 中選擇 Deploy from a branch。
4. Branch 選擇 `main`，資料夾選擇 `/(root)`，儲存。
5. 等待 GitHub 完成 Pages 部署，再開啟專案網站網址。

`.nojekyll` 讓 GitHub Pages 直接提供 HTML 和字型檔案。修改教材後推送至指定分支，Pages 便可依設定重新部署。

## 數學驗證與品質檢查

2026-12-23 對原有教材進行完整內容稽核。

| 檢驗項目 | 結果 |
| --- | --- |
| 48 種技巧的盤面及推理講解 | 逐題核對，未發現需修正的錯誤 |
| 78 個盤面 | 全部存在唯一解 |
| 5,785 個候選數標記 | 與當前盤面重新計算的候選相符 |
| 104 個紅字候選刪除 | 均非對應盤面唯一解中的值 |
| 入門實戰 45 步 | 逐步驗證，與完整答案一致 |
| 進階實戰 25 步 | 逐步驗證，與完整答案一致 |
| 6 題練習 | 盤面、候選數、解法和對應技巧一致 |

### 驗證原理

- 從實際 SVG 盤面讀取座標、已填數字、候選標記與紅字刪除。
- 根據每格所屬排、欄及宮計算初始候選數。
- 使用回溯搜尋枚舉合法解；找到第二組解即判為非唯一。
- 驗證所有標為可刪除的候選數均不會移除唯一解的答案。
- 依序套用 70 個填數步驟，核對每一步顯示的單值格或唯一位置，進階盤的起始交替鏈另行驗證。
- 進階技巧檢查包含數組、魚形、強弱關係、候選互斥、唯一矩形、BUG + 1、反證分支及單數模板等。
- 搭配人工閱讀核對講解文字與盤面。程式檢驗不能替代所有自然語言細節的人工審閱。

### 重新執行驗證

網站本身不需要 Python。僅執行本機驗證時需要 Python 3 與 lxml。

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r tests/requirements.txt
python3 tests/audit.py
python3 tests/logic.py
```

Windows PowerShell 啟用虛擬環境的對應命令為 `.venv\\Scripts\\Activate.ps1`。驗證程式遇到錯誤會回傳非零結束碼。測試規則與座標解析針對本版教材格式設計，若修改 SVG 結構或題目，須同步檢視解析及測試。

## 內容來源及授權

- [HoDoKu](https://hodoku.sourceforge.net/en/techniques.php)：技巧分類與參考教材；BUG + 1 範例依該技術頁的盤面重繪並重新驗算。
- [Sudoku Coach](https://sudoku.coach/en/learn)：延伸學習與技巧分類。
- [芫荽 Iansui](https://github.com/ButTaiwan/iansui)：繁體中文手寫字型，SIL Open Font License 1.1，詳見 `OFL.txt`。
- [DejaVu Fonts](https://dejavu-fonts.github.io/)：盤面數字字型，詳見 `DejaVu.txt`。

本專案保留來源標示與字型授權文件。教材內容及程式未另行宣告新的開源授權；各第三方素材仍適用其原始授權條件。

## 維護建議

教材修訂應先確認盤面、候選與推理條件，再修改對應頁面。修改後執行驗證程式，確認頁碼跳轉、手機縮放、字型載入與完整答案頁。若回報勘誤，建議提供頁碼、座標、原有數字或候選以及推理依據。

