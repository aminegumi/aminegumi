from pathlib import Path
from playwright.sync_api import sync_playwright, expect
out = Path("portfolio-screenshots")
out.mkdir(exist_ok=True)
with sync_playwright() as p:
    browser = p.chromium.launch()
    for width,height,name in [(1440,1000,"desktop"), (390,844,"mobile")]:
        page = browser.new_page(viewport={"width":width,"height":height}, device_scale_factor=1)
        errors=[]
        page.on("pageerror", lambda e: errors.append(str(e)))
        response=page.goto("http://127.0.0.1:8000/")
        assert response.status == 200
        expect(page.get_by_role("heading",level=1)).to_contain_text("L'IA")
        expect(page.locator("article.project")).to_have_count(3)
        assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth"), "Horizontal overflow"
        assert page.evaluate("getComputedStyle(document.body).backgroundColor") == "rgb(16, 29, 46)", "Stylesheet missing"
        for section in ["projects","experience","skills","contact"]:
            page.locator("nav a[href='#"+section+"']").click()
            expect(page.locator("#"+section)).to_be_visible()
            assert page.evaluate("location.hash") == "#"+section
        assert not errors, errors
        for link in page.locator("a[href^='https://']").all():
            assert link.get_attribute("href").startswith(("https://github.com/aminegumi","https://fr.linkedin.com/in/mohammed-amine-agoumi"))
        page.goto("http://127.0.0.1:8000/")
        page.screenshot(path=str(out/(name+".png")),full_page=True)
        page.close()
    browser.close()
print("Desktop and mobile portfolio checks passed.")
