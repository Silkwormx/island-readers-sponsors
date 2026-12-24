import sys, json
from playwright.sync_api import sync_playwright
steps=json.loads(sys.argv[1]); out=sys.argv[2]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",headless=True,args=["--autoplay-policy=no-user-gesture-required"])
    pg=b.new_page(viewport={"width":1440,"height":900}, device_scale_factor=1.5)
    pg.goto("https://islandreadersapp.com/"); pg.wait_for_load_state("networkidle"); pg.wait_for_timeout(2500)
    for s in steps:
        k=s[0]
        if k=="hash": pg.evaluate("h=>location.hash=h", s[1]); pg.wait_for_timeout(s[2] if len(s)>2 else 2500)
        elif k=="click": pg.locator(s[1]).first.click(force=True); pg.wait_for_timeout(s[2] if len(s)>2 else 2500)
        elif k=="text": pg.get_by_text(s[1], exact=True).first.click(force=True); pg.wait_for_timeout(s[2] if len(s)>2 else 2500)
        elif k=="xy": pg.mouse.click(s[1],s[2]); pg.wait_for_timeout(s[3] if len(s)>3 else 2500)
        elif k=="wait": pg.wait_for_timeout(s[1])
        elif k=="shot": pg.screenshot(path=s[1])
    pg.screenshot(path=out)
    print("HASH", pg.evaluate("location.hash"))
    print(pg.evaluate("document.body.innerText")[:1200])
    print(pg.evaluate("[...document.querySelectorAll('button,a,[role=button]')].filter(e=>e.offsetParent).map(e=>(e.innerText||e.getAttribute('aria-label')||'').trim().replace(/\\s+/g,' ').slice(0,40)+' #'+(e.id||'')+' .'+String(e.className).slice(0,30)).slice(0,60).join('\\n')"))
    b.close()
