import os
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

def check_layout(page):
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth + 1'), 'Horizontal overflow'

def run(page, base):
    page.goto(base+'/',wait_until='networkidle')
    expect(page.locator('[data-kind]')).to_have_count(5)
    page.get_by_role('button',name='Mobile',exact=True).click()
    expect(page.locator('[data-kind]:visible')).to_have_count(2)
    page.get_by_role('button',name='Read the case study').last.click()
    expect(page.locator('#case-dialog')).to_be_visible()
    page.keyboard.press('Escape')
    expect(page.locator('#case-dialog')).not_to_be_visible()
    page.get_by_role('button',name='All projects').click()
    assert page.locator('.project-image img').evaluate_all('(images)=>images.every(i=>i.complete&&i.naturalWidth>0)')
    initial=page.locator('body').get_attribute('data-theme')
    target='light' if initial=='dark' else 'dark'
    page.get_by_role('button',name='Use '+target+' theme').click()
    expect(page.locator('body')).to_have_attribute('data-theme',target)
    page.reload(wait_until='networkidle')
    expect(page.locator('body')).to_have_attribute('data-theme',target)
    page.get_by_role('button',name='Use '+initial+' theme').click()
    for width in [360,390,768,1440]:
        page.set_viewport_size({'width':width,'height':900});check_layout(page)
    page.goto(base+'/projects.html',wait_until='networkidle')
    expect(page.locator('[data-kind]')).to_have_count(5)
    assert page.locator('a[href*=SimpleRestApi]').count()==0
    check_layout(page)


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH', '/usr/bin/chromium'), headless=True, args=['--no-sandbox'])
        page = browser.new_page(viewport={'width':1440,'height':1000})
        errors=[]
        page.on('pageerror', lambda error: errors.append(str(error)))
        run(page, os.environ.get('BASE_URL', 'http://127.0.0.1:8771'))
        assert not errors, errors
        browser.close()

if __name__ == '__main__':
    main()
