from mcp.server.fastmcp import FastMCP
from playwright.async_api import async_playwright
import asyncio

# יצירת מופע של השרת
mcp = FastMCP("WeatherIsrael")

# משתנה גלובלי לשמירת מצב הדפדפן בין הפעלות הכלים השונים
browser_state = {
    "playwright": None,
    "browser": None,
    "page": None
}

@mcp.tool()
async def open_weather_forecast_israel() -> str:
    """פותח את הדפדפן ומנווט לדף התחזית של אתר מזג האוויר הישראלי."""
    
    # אתחול הדפדפן רק אם הוא עדיין לא פתוח
    if browser_state["page"] is None:
        browser_state["playwright"] = await async_playwright().start()
        # הגדרת headless=False כדי שהדפדפן יפתח מול העיניים שלנו
        browser_state["browser"] = await browser_state["playwright"].chromium.launch(headless=False)
        browser_state["page"] = await browser_state["browser"].new_page()
    
    # ניווט לאתר
    await browser_state["page"].goto("https://www.weather2day.co.il/forecast")
    # המתנה קלה לטעינת הדף
    await browser_state["page"].wait_for_load_state("networkidle")
    
    return "הדפדפן נפתח וניווט בהצלחה לאתר מזג האוויר."

@mcp.tool()
async def enter_weather_forecast_city_israel(city_name: str) -> str:
    """מקבל שם של עיר בישראל ומזין אותה בשדה החיפוש באתר."""
    
    page = browser_state["page"]
    if not page:
        return "שגיאה: הדפדפן לא פתוח. יש להפעיל קודם את הכלי open_weather_forecast_israel."

    # איתור שדה החיפוש (תיבת טקסט)
    # אנו משתמשים בסלקטור כללי שמחפש input מסוג טקסט או חיפוש
    search_input = page.locator('input[type="text"], input[type="search"]').first
    
    # לחיצה על השדה והזנת שם העיר
    await search_input.click()
    await search_input.fill(city_name)
    
    # המתנה קלה כדי לתת לרשימה הנפתחת (Autocomplete) זמן להופיע
    await page.wait_for_timeout(1500)
    
    return f"העיר '{city_name}' הוזנה בהצלחה בשדה החיפוש."

@mcp.tool()
async def select_weather_forecast_city_israel() -> str:
    """בוחר את העיר הראשונה מתוך הרשימה הנפתחת וטוען את התחזית."""
    
    page = browser_state["page"]
    if not page:
        return "שגיאה: הדפדפן לא פתוח."

    # שימוש במקלדת כדי לרדת לתוצאה הראשונה וללחוץ אנטר
    await page.keyboard.press("ArrowDown")
    await page.wait_for_timeout(500)
    await page.keyboard.press("Enter")
    
    # המתנה לטעינת דף התחזית של העיר הספציפית
    await page.wait_for_load_state("networkidle")
    await page.wait_for_timeout(2000) # המתנה נוספת ליתר ביטחון
    
    return "העיר נבחרה בהצלחה ודף התחזית פתוח כעת בדפדפן."

if __name__ == "__main__":
    # הפעלת השרת
    mcp.run()
