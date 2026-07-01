# NSTC 大專生研究創作獎教練

協助學生規劃、撰寫與修改國科會大專學生研究計畫及成果報告的 Agent Skill。

本 Skill 整理 111–114 年度研究創作獎的跨領域共通特徵，以及五大領域、51 個專長的研究與寫作建議。

## 功能

- 依研究主題路由至人文社會、工程技術、數理科學、生命科學或科學教育。
- 提供選題、方法、創新點、報告結構與寫作建議。
- 依主題、領域與專長搜尋真實得獎計畫編號。
- 檢查學生草稿，提出可執行的修改方向。

## 安裝

使用 [Vercel Skills CLI](https://www.skills.sh/docs/cli) 安裝：

```bash
npx skills add MO7YW4NG/research-award-coach --skill research-award-coach -g
```

或安裝於單一專案：

```bash
npx skills add MO7YW4NG/research-award-coach --skill research-award-coach
```

## 使用

在 prompt 中呼叫：

```text
/research-award-coach 請檢查我的研究問題與方法是否對齊。
```

其他範例：

```text
/research-award-coach 幫我把這份工程技術計畫的創新點寫得更具體。
/research-award-coach 我想研究生成式 AI 對學習的影響，請建議領域、方法與參考案例。
```

也可以直接查詢公開得獎名單：

```bash
python skills/research-award-coach/scripts/find_examples.py "機器學習" --discipline "工程技術" --limit 5
```

腳本只使用 Python 標準函式庫。

## 結構

```text
skills/research-award-coach/
  SKILL.md          Skill 工作流程
  references/       跨領域、領域與專長建議
  assets/           公開得獎名單
  scripts/          案例查詢與 smoke test
  agents/           Codex 顯示資訊
```

## 資料範圍與限制

- 資料範圍為 111–114 年度研究創作獎。
- 歷屆作品的共同特徵不代表評審標準，也不保證獲獎。
- 本專案不是國科會官方服務；申請規定請以國科會最新公告為準。

## License

[MIT](LICENSE)
