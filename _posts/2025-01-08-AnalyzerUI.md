---
layout: post
title: AnalyzerUI
categories: [Projects]
tags: [產品, C#]
share-description: "AnalyzerUI 是氣體檢測儀器的設定與資料採集記錄軟體，這裡有安裝檔、操作手冊與更新紀錄。"
---
![AnalyzerUI](https://github.com/yazelin/yazelin.github.io/releases/download/blog-images/Release-AnalyzerUI-AnalyzerUI-Icon-32.png) AnalyzerUI 是由![CTLogo](https://github.com/yazelin/yazelin.github.io/releases/download/blog-images/Release-AnalyzerUI-CTLogo-32.png) [Ching-Tech](https://ching-tech.com/)開發的氣體檢測儀器設定及資料採集記錄軟體

本軟體採用實體USB License Key 方式授權使用

歡迎諮詢 ![CTLogo](https://github.com/yazelin/yazelin.github.io/releases/download/blog-images/Release-AnalyzerUI-CTLogo-32.png) [擎添工業](https://ching-tech.com/)
- Addr 248 新北市五股區成泰路一段194-8號 J棟 擎添工業
- Tel (02) 2903-2788
- Fax (02) 2903-9518
- Email chieu@ms43.hinet.net

---
### Release

- AnalyzerUI v1.0 (20250115) 
[下載安裝檔](https://github.com/yazelin/yazelin.github.io/releases/download/blog-images/AnalyzerUI.zip) / 
[操作手冊](https://docs.google.com/presentation/d/1vMC8totW6PzqluOyhYm6pcSRuT_h-w-1fbskHXCPBik/edit?usp=sharing)


---
### Release Note

2025/01/15
- History-鎖定按鈕與圖示移除，改為按狀態快選單標題來切換
- History-資料表內儀器狀態，改為延續前一筆資料儀器狀態，儀器狀態預設初始值為NONE
- History-數值顯示皆改為小數點後1位數
- History-儀器狀態與備註快速選單可由appSettings.json內新增

2025/01/14
- 使用VSIX 發佈安裝檔 Installer.msi及Setup.exe
- appSettings.json 儲存路徑為 C:/Users/(user)/AppData/Local/appSettings.json
- 預設開啟Template與儲存Excel路徑設為桌面

2025/01/10
- 以壓縮檔自我解壓檔發佈 AnalyzerUI.exe