import os
from playwright.sync_api import sync_playwright,expect

def run():
 base=os.environ.get('BASE_URL','http://127.0.0.1:8802')
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),headless=True,args=['--no-sandbox'])
  page=b.new_page(viewport={'width':1440,'height':1000});errors=[];page.on('pageerror',lambda error:errors.append(str(error)))
  page.goto(base,wait_until='networkidle')
  expect(page.locator('[data-kind]')).to_have_count(5)
  expect(page.locator('[data-screen]')).to_have_count(0)
  expect(page.locator('body')).to_have_attribute('data-theme','dark')
  expect(page.locator('#star-boost')).to_be_enabled()
  page.locator('#star-boost').click();expect(page.locator('#star-boost')).to_have_attribute('aria-pressed','true')
  page.get_by_role('button',name='Flutter',exact=True).click();expect(page.locator('#lab-title')).to_have_text('A useful flow, close to the user.')
  page.get_by_role('button',name='Run the illustration').click();expect(page.locator('#lab-status')).to_have_text('Illustration complete')
  expect(page.locator('.lab-route .done')).to_have_count(3)
  page.get_by_role('button',name='Integration',exact=True).click();expect(page.locator('.lab-route .done')).to_have_count(0)
  expect(page.locator('#lab-node-0')).to_have_text('Map the partner contract')
  page.locator('[data-expertise="delivery"]').click();expect(page.locator('#expertise-title')).to_have_text('Follow the work into real use.')
  page.goto(base+'/projects.html',wait_until='networkidle');expect(page.locator('[data-screen]')).to_have_count(4)
  page.locator('[data-screen="reports"]').click();expect(page.locator('#screen-dialog')).to_be_visible();expect(page.locator('#screen-full')).to_have_attribute('src',base+'/assets/work/wuduh-reports.png')
  page.keyboard.press('Escape');expect(page.locator('#screen-dialog')).not_to_be_visible()
  page.goto(base,wait_until='networkidle')
  page.get_by_role('button',name='Pause animation',exact=True).click();expect(page.locator('html')).to_have_attribute('data-motion','off')
  page.reload(wait_until='networkidle');expect(page.locator('html')).to_have_attribute('data-motion','off');expect(page.locator('#star-boost')).to_be_disabled()
  for width in [360,390,768,1440]:
   page.set_viewport_size({'width':width,'height':900})
   assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),f'Horizontal overflow at {width}'
  for img in page.locator('img:visible').all():img.scroll_into_view_if_needed()
  assert page.locator('img:visible').evaluate_all('(images)=>images.every(i=>i.complete&&i.naturalWidth>0)')
  assert not errors,errors
  context=b.new_context(reduced_motion='reduce');reduced=context.new_page();reduced.goto(base,wait_until='networkidle');expect(reduced.locator('html')).to_have_attribute('data-motion','off');expect(reduced.locator('#star-boost')).to_be_disabled();context.close()
  b.close()
 print('Workflow illustration, expertise explorer, gallery dialogs, persistent motion controls, reduced motion and responsive layouts passed.')

if __name__=='__main__':run()
