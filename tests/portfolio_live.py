"""Inspect the public site, not the local preview. On main verify deployed asset bytes."""
import hashlib
import os
from pathlib import Path
import time
from urllib.parse import urljoin
from playwright.sync_api import sync_playwright, expect
base = "https://aminegumi.github.io/aminegumi/"
strict = os.environ.get("GITHUB_EVENT_NAME") == "push"
out=Path("portfolio-live-screenshots")
out.mkdir(exist_ok=True)
with sync_playwright() as p:
    request=p.request.new_context(extra_http_headers={"Cache-Control":"no-cache"})
    if strict:
        for attempt in range(24):
            try:
                for file in ("index.html","style.css","assets/portrait-hq.webp"):
                    url=urljoin(base,file)+"?revision="+os.environ.get("GITHUB_SHA","main")
                    response=request.get(url,timeout=10000)
                    assert response.ok, f"{file}: HTTP {response.status}"
                    assert hashlib.sha256(response.body()).digest() == hashlib.sha256((Path("docs")/file).read_bytes()).digest(), f"Stale deployed {file}"
                print("LIVE ASSET MATCH: index, CSS, portrait")
                break
            except Exception as e:
                if attempt==23: raise
                print(f"Deployment not yet matching: {e}")
                time.sleep(5)
    browser=p.chromium.launch()
    for width,height,name in [(1448,1086,"desktop"),(390,844,"mobile")]:
        page=browser.new_page(viewport={"width":width,"height":height},device_scale_factor=1)
        failed=[]
        page.on("response", lambda r: failed.append(f"{r.status} {r.url}") if r.status>=400 else None)
        response=page.goto(base+"?check="+str(int(time.time())),wait_until="networkidle",timeout=30000)
        assert response and response.ok, "Public page unavailable"
        print(f"LIVE {name} URL={page.url} title={page.title()}")
        print(page.evaluate("""() => ({design:document.querySelector('meta[name=portfolio-design]')?.content, background:getComputedStyle(document.body).backgroundColor, styles:[...document.styleSheets].map(x=>x.href), portrait:[...document.images].map(x=>({w:x.naturalWidth,h:x.naturalHeight,src:x.getAttribute('src')})), overflow:document.documentElement.scrollWidth>innerWidth})"""))
        page.screenshot(path=str(out/(name+".png")),full_page=True)
        if strict:
            expect(page.locator("meta[name=portfolio-design]")).to_have_attribute("content","editorial-v2")
            assert page.locator(".portrait img").evaluate("img=>img.complete && img.naturalWidth===540")
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
            assert not failed, failed
        page.close()
    browser.close()
