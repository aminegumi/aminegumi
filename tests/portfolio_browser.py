from pathlib import Path
from playwright.sync_api import sync_playwright, expect
out = Path("portfolio-screenshots")
out.mkdir(exist_ok=True)
with sync_playwright() as p:
    browser = p.chromium.launch()
    for width,height,name in [(1448,1086,"desktop"), (768,1024,"tablet"), (390,844,"mobile"), (320,720,"small-mobile")]:
        page = browser.new_page(viewport={"width":width,"height":height}, device_scale_factor=1)
        errors=[]
        page.on("pageerror", lambda e: errors.append(str(e)))
        response=page.goto("http://127.0.0.1:8000/")
        assert response.status == 200
        expect(page.get_by_role("heading",level=1)).to_contain_text("Mohammed Amine")
        expect(page.locator("article.project")).to_have_count(3)
        assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth"), "Horizontal overflow"
        assert page.evaluate("getComputedStyle(document.body).backgroundColor") == "rgb(11, 11, 11)", "Stylesheet missing"
        expect(page.locator(".portrait img")).to_be_visible()
        assert page.locator(".portrait img").evaluate("(img) => img.complete && img.naturalWidth === 540 && img.naturalHeight === 659"), "Portrait failed to load"
        assert page.evaluate("getComputedStyle(document.documentElement).getPropertyValue('--cream').trim()") == "#F3E7D6"
        assert page.locator(".hero").evaluate("(el) => getComputedStyle(el).gridTemplateColumns.split(' ').length") == (2 if width > 760 else 1)
        assert page.locator("meta[name=portfolio-design]").get_attribute("content") == "editorial-v2"
        page.screenshot(path=str(out/(name+"-review.png")),full_page=True)
        if width >= 1200:
            print("DESKTOP BOXES", {selector: page.locator(selector).bounding_box() for selector in (".hero","#projects",".project","#experience") if page.locator(selector).count()==1})
            assert page.locator("#projects").bounding_box()["y"] < 570, "Hero consumes too much space"
            assert page.locator("#experience").bounding_box()["y"] < 830, "Project cards consume too much space"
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
print("Desktop, tablet, mobile and portrait checks passed.")
