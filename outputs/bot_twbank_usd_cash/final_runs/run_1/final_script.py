import asyncio
from pathlib import Path

from playwright.async_api import async_playwright

RUN_DIR = Path(__file__).resolve().parent
SCREENSHOT_DIR = RUN_DIR / "screenshots"
SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)
LOG_PATH = RUN_DIR / "final_script_log.txt"
LOG_PATH.write_text("", encoding="utf-8")


def log_step(step: int, message: str) -> None:
    line = f"step {step} action: {message}\n"
    with LOG_PATH.open("a", encoding="utf-8") as f:
        f.write(line)
    print(line, end="")


async def main() -> None:
    async with async_playwright() as playwright:
        browser = await playwright.firefox.launch(headless=True)
        context = await browser.new_context(viewport={"width": 1280, "height": 1800})
        page = await context.new_page()

        await page.goto("https://rate.bot.com.tw/xrt?Lang=zh-TW", wait_until="domcontentloaded")
        await page.wait_for_timeout(2000)
        await page.screenshot(
            path=str(SCREENSHOT_DIR / "final_execution_1_open_exchange_page.png")
        )
        log_step(1, "open Bank of Taiwan exchange-rate page")

        usd_row = page.locator("table tbody tr").filter(has_text="美金 (USD)").first
        await usd_row.wait_for(timeout=10000)
        await usd_row.screenshot(
            path=str(SCREENSHOT_DIR / "final_execution_2_capture_usd_row.png")
        )
        log_step(2, "locate USD row and capture row-level evidence")

        cells = usd_row.locator("td")
        cash_buy_in = (await cells.nth(1).inner_text()).strip()
        cash_sell_out = (await cells.nth(2).inner_text()).strip()

        final_response = (
            f"最新美金現鈔匯率：買入 {cash_buy_in}，賣出 {cash_sell_out}"
        )
        with LOG_PATH.open("a", encoding="utf-8") as f:
            f.write(f"\nFINAL_RESPONSE: {final_response}\n")

        print(final_response)

        await browser.close()


if __name__ == "__main__":
    asyncio.run(main())
