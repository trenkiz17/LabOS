from pathlib import Path
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parent
n = root.name
with sync_playwright() as w:
    b = w.chromium.launch()
    p = b.new_page(viewport={"width": 1280, "height": 880})
    errors = []
    p.on("pageerror", lambda e: errors.append(str(e)))
    p.on("dialog", lambda d: d.accept())
    p.set_default_timeout(4500)
    p.goto((root / "index.html").resolve().as_uri())

    def click(s):
        p.click(s)

    def val(k, v):
        p.fill("#" + k, str(v))

    def txt(s):
        return p.inner_text(s)

    assert not errors, errors

    for width in (360, 768, 1300):
        p.set_viewport_size({"width": width, "height": 840})
        assert p.evaluate("document.documentElement.scrollWidth<=innerWidth"), (
            n,
            width,
            p.evaluate("document.documentElement.scrollWidth"),
        )
    click("#theme")
    click("#theme")
    click("#new")
    val("filename", "Teste")
    val("note", "Olá")
    click("#store")
    click("#show")
    click("#launch button:nth-child(2)")
    p.get_by_role("button", name="Teste", exact=True).click()
    assert p.input_value("#note") == "Olá"
    click("#show")
    click("#launch button:nth-child(3)")
    for k in ["7", "×", "3", "="]:
        p.locator("#keys button").get_by_text(k, exact=True).click()
    assert p.input_value("#display") == "21"

    assert not errors, errors
    b.close()
    print("OK", n)
