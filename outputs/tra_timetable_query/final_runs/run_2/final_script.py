import argparse
from pathlib import Path
from typing import Any

from playwright.sync_api import sync_playwright

URL = "https://www.railway.gov.tw/tra-tip-web/tip/tip001/tip112/gobytime"
DEFAULT_START_STATION = "1000-臺北"
DEFAULT_END_STATION = "7000-花蓮"
DEFAULT_RIDE_DATE = "2026/07/11"
DEFAULT_START_TIME = "09:00"
DEFAULT_END_TIME = "17:00"
DEFAULT_TIME_MODE = "departure"
DEFAULT_TRANSFER = "ONE"
DEFAULT_TRAIN_TYPE = "ALL"
DEFAULT_QUERY_CLASSIFICATION = "NORMAL"


def norm(text: str) -> str:
    return " ".join(text.split())


def append_log(log_path: Path, line: str) -> None:
    with log_path.open("a", encoding="utf-8") as f:
        f.write(line + "\n")


def search_tra_timetable(
    start_station: str,
    end_station: str,
    ride_date: str,
    start_time: str,
    end_time: str,
    time_mode: str,
    transfer: str,
    train_type: str,
    query_classification: str,
) -> dict[str, Any]:
    """Query TRA timetable by route/date/time window and return available trains.

    Args:
        start_station: Departure station with code-name format for TRA form input.
            Format: "<4-digit-code>-<station-name>". Default: "1000-臺北".
        end_station: Destination station with code-name format for TRA form input.
            Format: "<4-digit-code>-<station-name>". Default: "7000-花蓮".
        ride_date: Date used for the timetable search.
            Format: "YYYY/MM/DD". Default: "2026/07/11".
        start_time: Start of the query time window.
            Format: "HH:MM" in 30-minute increments. Default: "09:00".
        end_time: End of the query time window.
            Format: "HH:MM" in 30-minute increments. Default: "17:00".
        time_mode: Time interpretation mode for the search.
            Allowed values: "departure" or "arrival". Default: "departure".
        transfer: Transfer condition value from the site radio options.
            Allowed values: "ONE", "NORMAL", "MORE_THAN_ONE". Default: "ONE".
        train_type: Train type condition value from the site radio options.
            Allowed values: "ALL", "RESERVED_TRAIN", "NON_RESERVED". Default: "ALL".
        query_classification: Query classification from the site radio options.
            Allowed values: "NORMAL", "BUSINESS", "FREE_SEAT". Default: "NORMAL".

    Returns:
        dict with keys ``criteria`` (dict), ``result_count`` (int), and
        ``results`` (list[dict[str, str]]) where each item includes train,
        depart, arrive, duration, and via.
    """
    run_dir = Path(__file__).resolve().parent
    screenshot_dir = run_dir / "screenshots"
    screenshot_dir.mkdir(parents=True, exist_ok=True)
    log_path = run_dir / "final_script_log.txt"
    log_path.write_text("", encoding="utf-8")
    append_log(
        log_path,
        "step 0 params: "
        f"start_station={start_station} "
        f"end_station={end_station} "
        f"ride_date={ride_date} "
        f"start_time={start_time} "
        f"end_time={end_time} "
        f"time_mode={time_mode} "
        f"transfer={transfer} "
        f"train_type={train_type} "
        f"query_classification={query_classification}",
    )

    step_no = 1

    def log_step(action: str) -> int:
        nonlocal step_no
        append_log(log_path, f"step {step_no} action: {action}")
        current = step_no
        step_no += 1
        return current

    with sync_playwright() as pw:
        browser = pw.firefox.launch(headless=True)
        page = browser.new_page(viewport={"width": 1280, "height": 1800})

        step = log_step("Open timetable page and enforce mode as 依時刻")
        page.goto(URL, wait_until="networkidle")
        page.locator("a.btn.btn-lg.btn-linear", has_text="依時刻").first.click()
        page.screenshot(path=str(screenshot_dir / f"final_execution_{step}_cp1_mode.png"))

        step = log_step(f"Set departure station to {start_station}")
        page.fill("#startStation", start_station)
        page.keyboard.press("Tab")
        page.screenshot(path=str(screenshot_dir / f"final_execution_{step}_cp2_start_station.png"))

        step = log_step(f"Set destination station to {end_station}")
        page.fill("#endStation", end_station)
        page.keyboard.press("Tab")
        page.screenshot(path=str(screenshot_dir / f"final_execution_{step}_cp3_end_station.png"))

        transfer_selector_map = {
            "ONE": "#option1",
            "NORMAL": "#option2",
            "MORE_THAN_ONE": "#option3",
        }
        time_mode_selector_map = {
            "departure": "#startOrEndTime1",
            "arrival": "#startOrEndTime2",
        }
        train_type_selector_map = {
            "ALL": "#trainTypeList1",
            "RESERVED_TRAIN": "#trainTypeList2",
            "NON_RESERVED": "#trainTypeList3",
        }
        query_classification_selector_map = {
            "NORMAL": "#queryClassification1",
            "BUSINESS": "#queryClassification2",
            "FREE_SEAT": "#queryClassification3",
        }

        if transfer not in transfer_selector_map:
            raise ValueError(f"Unsupported transfer value: {transfer}")
        if time_mode not in time_mode_selector_map:
            raise ValueError(f"Unsupported time_mode value: {time_mode}")
        if train_type not in train_type_selector_map:
            raise ValueError(f"Unsupported train_type value: {train_type}")
        if query_classification not in query_classification_selector_map:
            raise ValueError(
                f"Unsupported query_classification value: {query_classification}"
            )

        step = log_step(f"Set transfer condition to {transfer}")
        page.check(transfer_selector_map[transfer])
        page.screenshot(path=str(screenshot_dir / f"final_execution_{step}_cp4_transfer_one.png"))

        step = log_step(f"Set ride date to {ride_date}")
        page.fill("#rideDate", ride_date)
        page.keyboard.press("Tab")
        page.screenshot(path=str(screenshot_dir / f"final_execution_{step}_cp5_date.png"))

        step = log_step(f"Set time window to {start_time}-{end_time} using {time_mode}")
        page.check(time_mode_selector_map[time_mode])
        page.select_option("#startTime", start_time)
        page.select_option("#endTime", end_time)
        page.screenshot(path=str(screenshot_dir / f"final_execution_{step}_cp6_time_window.png"))

        step = log_step(
            "Set train type to "
            f"{train_type} and query classification to {query_classification}"
        )
        page.check(train_type_selector_map[train_type])
        page.check(query_classification_selector_map[query_classification])
        page.screenshot(path=str(screenshot_dir / f"final_execution_{step}_cp7_train_and_classification.png"))

        step = log_step("Submit query and wait for timetable results")
        page.locator('input[name="query"]').first.click()
        page.wait_for_load_state("networkidle")
        page.wait_for_timeout(1500)
        page.screenshot(path=str(screenshot_dir / f"final_execution_{step}_cp8_results.png"))

        trip_rows = page.locator("tr.trip-column")
        row_count = trip_rows.count()

        results = []
        for i in range(row_count):
            row = trip_rows.nth(i)
            cells = row.locator("td")
            if cells.count() < 5:
                continue
            train = norm(cells.nth(0).inner_text())
            depart = norm(cells.nth(1).inner_text())
            arrive = norm(cells.nth(2).inner_text())
            duration = norm(cells.nth(3).inner_text())
            via = norm(cells.nth(4).inner_text())
            results.append(
                {
                    "train": train,
                    "depart": depart,
                    "arrive": arrive,
                    "duration": duration,
                    "via": via,
                }
            )

        append_log(log_path, f"FINAL_RESULTS_COUNT: {len(results)}")
        for idx, item in enumerate(results, start=1):
            line = (
                f"FINAL_RESULT_{idx}: {item['train']} | {item['depart']} -> {item['arrive']}"
                f" | {item['duration']} | 經由 {item['via']}"
            )
            append_log(log_path, line)
            print(line)

        browser.close()
    return {
        "criteria": {
            "start_station": start_station,
            "end_station": end_station,
            "ride_date": ride_date,
            "start_time": start_time,
            "end_time": end_time,
            "time_mode": time_mode,
            "transfer": transfer,
            "train_type": train_type,
            "query_classification": query_classification,
        },
        "result_count": len(results),
        "results": results,
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description=(search_tra_timetable.__doc__ or "").splitlines()[0].strip()
    )
    parser.add_argument(
        "--start-station",
        dest="start_station",
        type=str,
        default=DEFAULT_START_STATION,
        help="Departure station in format <4-digit-code>-<station-name>.",
    )
    parser.add_argument(
        "--end-station",
        dest="end_station",
        type=str,
        default=DEFAULT_END_STATION,
        help="Destination station in format <4-digit-code>-<station-name>.",
    )
    parser.add_argument(
        "--ride-date",
        dest="ride_date",
        type=str,
        default=DEFAULT_RIDE_DATE,
        help="Ride date in YYYY/MM/DD format.",
    )
    parser.add_argument(
        "--start-time",
        dest="start_time",
        type=str,
        default=DEFAULT_START_TIME,
        help="Start time in HH:MM format, usually 30-minute increments.",
    )
    parser.add_argument(
        "--end-time",
        dest="end_time",
        type=str,
        default=DEFAULT_END_TIME,
        help="End time in HH:MM format, usually 30-minute increments.",
    )
    parser.add_argument(
        "--time-mode",
        dest="time_mode",
        type=str,
        default=DEFAULT_TIME_MODE,
        choices=["departure", "arrival"],
        help="Time interpretation mode: departure or arrival.",
    )
    parser.add_argument(
        "--transfer",
        dest="transfer",
        type=str,
        default=DEFAULT_TRANSFER,
        choices=["ONE", "NORMAL", "MORE_THAN_ONE"],
        help="Transfer condition: ONE, NORMAL, or MORE_THAN_ONE.",
    )
    parser.add_argument(
        "--train-type",
        dest="train_type",
        type=str,
        default=DEFAULT_TRAIN_TYPE,
        choices=["ALL", "RESERVED_TRAIN", "NON_RESERVED"],
        help="Train type: ALL, RESERVED_TRAIN, or NON_RESERVED.",
    )
    parser.add_argument(
        "--query-classification",
        dest="query_classification",
        type=str,
        default=DEFAULT_QUERY_CLASSIFICATION,
        choices=["NORMAL", "BUSINESS", "FREE_SEAT"],
        help="Query classification: NORMAL, BUSINESS, or FREE_SEAT.",
    )
    args = parser.parse_args()
    result = search_tra_timetable(**vars(args))
    print(f"FINAL_RESULTS_COUNT: {result['result_count']}")


if __name__ == "__main__":
    main()
