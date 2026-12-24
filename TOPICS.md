# 還沒寫成文章的題材


## 動得多、還沒寫的 repo

- [larch-preview](https://github.com/yazelin/larch-preview)：19 筆提交。
  - 本機工作室 Windows 版（0.2.0） (#16)
  - 本機工作室：修好已知問題（確認視窗、視窗大小、RPG 打字掉字、無 id 專案、斷線雜訊、拖檔、同步取消）＋0.1.5 (#15)
  - 推送到 Larch 按鈕一直能按：按下先比對，沒改動直接說、有改動列出來確認才推
  - 桌面程式換新圖示（笑臉螢幕加鉛筆），版本 0.1.4
- [larch-vn-skill](https://github.com/yazelin/larch-vn-skill)：4 筆提交。在 Larch 平台做視覺小說的 skill：實測出來的卡片欄位、立繪動畫、轉場、標題畫面與踩過的坑
  - 介面 CSS 部位：R2 圖第一次出現會閃，改用 data URI（12-06《第一個上車的是我》實測）
  - 介面網址白名單提到最前面：CSS 部位的圖片不能走 jsDelivr（第二次踩到）
  - 插件更新說明要寫 manifest.releaseNote，summary 不會進日誌
  - 插件：assets 多素材欄位、showIf／row、字數上限；插件卡仍不能自動出聲，前一張卡的 BGM 會延續（2026-11-27 片尾字卷 1.1.0）
- [vtuber-shorts-skill](https://github.com/yazelin/vtuber-shorts-skill)：3 筆提交。把 AI VTuber 直播回放剪成直式精華短片的 skill
  - 加片尾帳號字卡 end_tag.py：最後 1.4 秒淡入帳號與訂閱邀請，不加長片長
  - 動態字幕：標題亂碼揭示、字幕逐字升起、笑點文字爆開(取自 Motion Library)；下載失敗重試
  - AI VTuber 直播剪直式精華短片 skill：分段下載、接觸表、逐字時間、合成與串接
