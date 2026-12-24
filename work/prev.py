import sys
from playwright.sync_api import sync_playwright
base="http://localhost:8771/"
P="/workspace/island-readers-sponsors/previews/"
errs=[]
def info(pg,label):
    d=pg.evaluate("""()=>{const de=document.documentElement;const bad=[...document.images].filter(i=>i.offsetParent!==null && (!i.complete||i.naturalWidth===0)).map(i=>i.src);
    const wide=[...document.querySelectorAll('body *')].filter(e=>{const r=e.getBoundingClientRect();return r.width>0 && r.right>de.clientWidth+1 && getComputedStyle(e).position!=='fixed'}).slice(0,8).map(e=>e.tagName+'.'+e.className);
    return {sw:de.scrollWidth,cw:de.clientWidth,bad,wide}}""")
    print(label,d)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",headless=True)
    pg=b.new_page(viewport={"width":1440,"height":900})
    pg.on("console", lambda m: errs.append(m.text) if m.type=="error" else None)
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(base); pg.wait_for_load_state("networkidle"); pg.wait_for_timeout(1200)
    pg.evaluate("document.fonts.ready")
    pg.screenshot(path=P+"desktop_hero.png"); info(pg,"hero")
    pg.evaluate("document.getElementById('app').scrollIntoView()")
    pg.wait_for_timeout(800)
    y=pg.evaluate("document.getElementById('app').getBoundingClientRect().top+scrollY")
    pg.evaluate(f"scrollTo(0,{y}+700)"); pg.wait_for_timeout(800)
    pg.screenshot(path=P+"desktop_app_mockups.png"); info(pg,"app")
    pg.evaluate("scrollTo(0, document.getElementById('options').getBoundingClientRect().top+scrollY-70)"); pg.wait_for_timeout(800)
    pg.screenshot(path=P+"desktop_tiers.png"); info(pg,"tiers")
    pg.evaluate("scrollTo(0, document.getElementById('signup').getBoundingClientRect().top+scrollY-70)"); pg.wait_for_timeout(800)
    pg.screenshot(path=P+"desktop_signup.png")
    # interactions
    pg.click("#tab2"); print("tab2 visible", pg.is_visible("#mock2"), "mock1 hidden", not pg.is_visible("#mock1"))
    pg.screenshot(path=P+"desktop_mockup2.png")
    pg.click("#tab3"); pg.screenshot(path=P+"desktop_mockup3.png")
    pg.click("#tab1")
    pg.click('.tg[data-mode="onetime"]'); print("prices", pg.evaluate("[...document.querySelectorAll('.amt,.per')].map(e=>e.textContent).join(' ')"))
    pg.screenshot(path=P+"desktop_tiers_onetime.png")
    pg.click('.tg[data-mode="monthly"]')
    pg.click('.tier-featured .tier-btn'); print("tier preselect", pg.evaluate("document.getElementById('fTier').value"))
    pg.click("#sponsorForm button[type=submit]"); print("error shown", pg.is_visible("#formError"))
    pg.fill("#fName","Test Sponsor"); pg.fill("#fEmail","test@example.com")
    pg.evaluate("window.location.href; ")
    pg.click("#sponsorForm button[type=submit]"); pg.wait_for_timeout(500)
    print("confirm", pg.is_visible("#confirm")); print(pg.inner_text("#cSummary"))
    pg.screenshot(path=P+"desktop_confirm.png")
    pg.click("#againBtn")
    pg.screenshot(path="/workspace/island-readers-sponsors/previews/desktop_full.png", full_page=True)
    ph=b.new_page(viewport={"width":390,"height":844}, device_scale_factor=2, is_mobile=True, has_touch=True)
    ph.goto(base); ph.wait_for_load_state("networkidle"); ph.wait_for_timeout(1200)
    ph.screenshot(path=P+"phone_hero.png"); info(ph,"phone hero")
    ph.screenshot(path=P+"phone_full.png", full_page=True)
    for sid in ["looks","options","signup"]:
        ph.evaluate(f"scrollTo(0, document.getElementById('{sid}').getBoundingClientRect().top+scrollY-60)"); ph.wait_for_timeout(600)
        ph.screenshot(path=P+f"phone_{sid}.png"); info(ph,"phone "+sid)
    ph.click("#tab2"); ph.screenshot(path=P+"phone_mockup2.png")
    print("console errors:", errs)
    b.close()
