# Task
前往臺灣銀行牌告匯率官網，查詢並回報最新的美金現鈔買入與賣出匯率

# Critical Points
- [x] CP1: 成功開啟臺灣銀行牌告匯率頁面，且畫面可見匯率表格與「美金 (USD)」列。（evidence: final_runs/run_1/screenshots/final_execution_1_open_exchange_page.png）
- [x] CP2: 從「美金 (USD)」列正確讀取「現金買入」與「現金賣出」兩欄數值。（evidence: final_runs/run_1/screenshots/final_execution_2_capture_usd_row.png）
- [x] CP3: 將最新美金現鈔買入與賣出匯率寫入 final_script_log.txt 並在程式輸出中回報。（evidence: final_runs/run_1/final_script_log.txt 與執行輸出）
