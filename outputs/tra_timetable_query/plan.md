# Task
幫我到下面台鐵網站，進行我提供的圖片中的查詢條件，並取得回報有哪些車次跟時段可以搭乘
https://www.railway.gov.tw/tra-tip-web/tip/tip001/tip112/gobytime

# Parameters
| name | type | source phrase from task | default | allowed / format |
|---|---|---|---|---|
| start_station | str | 圖片中的查詢條件（出發站） | 1000-臺北 | `<4位數代碼>-<站名>` |
| end_station | str | 圖片中的查詢條件（抵達站） | 7000-花蓮 | `<4位數代碼>-<站名>` |
| ride_date | str | 圖片中的查詢條件（日期） | 2026/07/11 | `YYYY/MM/DD` |
| start_time | str | 圖片中的查詢條件（時段起） | 09:00 | `HH:MM`（30分鐘粒度） |
| end_time | str | 圖片中的查詢條件（時段迄） | 17:00 | `HH:MM`（30分鐘粒度） |
| time_mode | str | 圖片中的查詢條件（查詢時段內時間） | departure | `departure` 或 `arrival` |
| transfer | str | 圖片中的查詢條件（限直達） | ONE | `ONE`、`NORMAL`、`MORE_THAN_ONE` |
| train_type | str | 圖片中的查詢條件（車種=全部） | ALL | `ALL`、`RESERVED_TRAIN`、`NON_RESERVED` |
| query_classification | str | 圖片中的查詢條件（查詢方式=一般） | NORMAL | `NORMAL`、`BUSINESS`、`FREE_SEAT` |

# Critical Points
- [x] CP1: 開啟台鐵列車時刻/車次查詢頁，查詢模式為「依時刻」。
	- Evidence: `final_runs/run_2/final_script_log.txt` step 1, `final_runs/run_2/screenshots/final_execution_1_cp1_mode.png`
- [x] CP2: 出發站設定為「1000-臺北」。
	- Evidence: `final_runs/run_2/final_script_log.txt` step 2, `final_runs/run_2/screenshots/final_execution_2_cp2_start_station.png`
- [x] CP3: 抵達站設定為「7000-花蓮」。
	- Evidence: `final_runs/run_2/final_script_log.txt` step 3, `final_runs/run_2/screenshots/final_execution_3_cp3_end_station.png`
- [x] CP4: 轉乘條件設定為「限直達」。
	- Evidence: `final_runs/run_2/final_script_log.txt` step 4, `final_runs/run_2/screenshots/final_execution_4_cp4_transfer_one.png`
- [x] CP5: 日期設定為「2026/07/11」。
	- Evidence: `final_runs/run_2/final_script_log.txt` step 5, `final_runs/run_2/screenshots/final_execution_5_cp5_date.png`
- [x] CP6: 查詢時段設定為「09:00 至 17:00」，且採「查詢時段內時間」。
	- Evidence: `final_runs/run_2/final_script_log.txt` step 6, `final_runs/run_2/screenshots/final_execution_6_cp6_time_window.png`
- [x] CP7: 車種設定為「全部」，查詢方式設定為「一般」。
	- Evidence: `final_runs/run_2/final_script_log.txt` step 7, `final_runs/run_2/screenshots/final_execution_7_cp7_train_and_classification.png`
- [x] CP8: 成功送出查詢並取得符合條件的車次與時段結果。
	- Evidence: `final_runs/run_2/final_script_log.txt` step 8 + FINAL_RESULT_* lines, `final_runs/run_2/screenshots/final_execution_8_cp8_results.png`
