from playwright.sync_api import sync_playwright
import time
U="http://127.0.0.1:8799/v3/"
with sync_playwright() as p:
    b=p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
    errs=[]
    for name,w,h in [("desk",1440,900),("mob",390,844)]:
        pg=b.new_page(viewport={"width":w,"height":h})
        pg.on("pageerror",lambda e:errs.append(str(e)))
        pg.on("console",lambda m:errs.append(m.text) if m.type=="error" else None)
        pg.goto(U+"#front"); time.sleep(3)
        pg.screenshot(path=f"v3b_{name}_home.png")
        for panel in ["rooms","listing","viewing"]:
            pg.click(f'.topbar [data-open="{panel}"]'); time.sleep(.8)
            pg.screenshot(path=f"v3b_{name}_{panel}.png")
            pg.keyboard.press("Escape"); time.sleep(.3)
        pg.click('.topbar [data-open="rooms"]'); time.sleep(.5)
        pg.click('.rooms button[data-room="pool"]'); time.sleep(3.5)
        pg.screenshot(path=f"v3b_{name}_jump_pool.png")
        print(name, pg.locator("#where").text_content(), pg.url)
        pg.close()
    print("ERRORS:",errs)
    b.close()
