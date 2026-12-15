---
layout: post
title: "快取壞掉才發現，Motion Library 已經有 MCP 了"
subtitle: "10/29 幫一個網頁動態效果收藏站做了每日快取和 AI 用的 skill。原站後來換網址、改版，快取停在 12/2。修的時候看到原站的 Q&A，作者已經提供 MCP，多數情況直接接那個就好。"
date: 2026-12-15
categories: [AI]
tags: [Motion Library, MCP, skill, 網頁動態效果, GitHub Actions]
author: Yaze Lin
---

![Motion Library 首頁：分類篩選按鈕下面是一排動態效果的即時預覽卡片](https://github.com/yazelin/yazelin.github.io/releases/download/blog-images/2026-12-15-motion-library-mcp.jpg)

[Motion Library 動態收藏](https://motion.kittenjam.com/) 是 Hannah 整理的網頁動態效果收藏站。文字、按鈕、卡片、背景這些效果都能直接在網頁上看到，每個附一段寫好的提示詞，貼給 AI 就能做出類似的效果。今天看的時候是 348 種，免費，不用註冊。

要替自己的網站加動畫，又講不出想要的是哪一種的人，很適合去逛。

## 讓 AI 自己去找：接官方的 MCP

MCP 是讓 AI 連到外部工具的一種接法。接上之後，不用自己開網頁找效果再複製貼上，直接跟 AI 說要什麼就好。

原站的 [Q&A](https://motion.kittenjam.com/faq/) 寫的步驟是這樣：

1. 在 claude.ai 打開「設定」裡的「連接器」，選「新增自訂連接器」。
2. 名稱填 Motion Library，網址填 `https://motion.kittenjam.com/mcp`。
3. 回到 Claude 或 Claude Code，直接說：「用 Motion Library 找一個磁吸按鈕的效果，套用到我的購買按鈕」。

用同一個帳號登入的 Claude Code 會自動帶到這個連接器。Cursor 這類工具也能接，在 MCP 設定裡新增一個遠端（HTTP）伺服器，網址填同一個，不需要金鑰。

我請 AI 實際連過一次，它拿到四個工具：搜尋效果、取得單一效果的提示詞、列出分類、看熱門排行。搜「磁吸」會找到磁吸按鈕和黏性游標。

## 我之前做的快取版

10/29 我請 AI 做了一個[每日快取站](https://yazelin.github.io/kittenjam-motion-library-mirror/)，外加一個讓 AI 用關鍵字查效果的 skill。那時候是 327 種。

12 月初原站換到新網址，版面也改了，每天自動抓取的排程開始失敗。狀態板上的紅字掛到 12/15 我才叫 AI 處理，那時候已經連敗 11 次。

修的時候改了三件事：

- 改抓新網址。
- 快取站放在子目錄，原站的檔案路徑要改寫，不然畫面出不來。
- 拿掉原站的流量統計，免得快取站的瀏覽算到作者頭上。

## 現在要用哪一個

一般情況接官方 MCP。它是作者自己維護的，也不用安裝任何檔案。

快取版的 skill 多一樣東西：它會把原站預覽動畫的 JS 和 CSS 一起印出來。MCP 回的是提示詞，沒有附程式。想知道預覽裡的時間和緩動是怎麼寫的，再用[這個 skill](https://github.com/yazelin/kittenjam-motion-library-mirror/tree/main/skills/motion-library)。

引用這些效果時，原站希望標註出處：參考 Hannah’s Motion Library <https://motion.kittenjam.com/>
