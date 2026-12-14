"""Check the static public demos without backend requests or private data."""
import os
from playwright.sync_api import sync_playwright,expect

def run(page,base):
    requests=[]
    page.on('request',lambda r:requests.append(r.url) if '/api/' in r.url else None)
    page.goto(base+'/demos/commerce/index.html?demo=1',wait_until='networkidle')
    expect(page.locator('.product-card')).to_have_count(4)
    expect(page.locator('#account-link')).to_have_attribute('href','https://github.com/Yaz001/E-Commerce-Application')
    page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
    page.goto(base+'/demos/tasks/index.html?demo=1',wait_until='networkidle')
    expect(page.locator('.task-row')).to_have_count(5)
    expect(page.locator('#account')).to_contain_text('Project source')
    page.get_by_role('button',name='New task').click()
    page.get_by_label('Task title').fill('Try the portfolio')
    page.get_by_label('Description',exact=True).fill('An interactive, local preview.')
    page.get_by_role('button',name='Save task').click()
    expect(page.locator('#total')).to_have_text('6')
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
    page.goto(base+'/demos/weather/index.html?demo=1',wait_until='networkidle')
    expect(page.locator('#temperature')).to_have_text('29°')
    page.get_by_role('button',name='°F',exact=True).click()
    expect(page.locator('#temperature')).to_have_text('84°')
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
    page.goto(base+'/demos/xo/',wait_until='networkidle')
    page.locator('.cell').first.click()
    expect(page.locator('.cell.x')).to_have_count(1)
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
    assert not requests,requests
if __name__=='__main__':
    with sync_playwright() as p:
        browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),headless=True,args=['--no-sandbox'])
        page=browser.new_page(viewport={'width':1440,'height':1000});errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
        run(page,os.environ.get('BASE_URL','http://127.0.0.1:8775'));assert not errors,errors;browser.close();print('Four static project demos passed without backend requests.')
