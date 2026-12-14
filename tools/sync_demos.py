"""Copy only public frontend assets from sibling project checkouts into this portfolio."""
from pathlib import Path
import argparse,shutil,hashlib,json
parser=argparse.ArgumentParser();parser.add_argument('--workspace',type=Path,required=True);args=parser.parse_args()
portfolio=Path(__file__).resolve().parents[1];workspace=args.workspace.resolve();sources={
 'commerce':('E-Commerce-Application','src/app/wwwroot'),
 'tasks':('TaskManagementSystem','src/api/wwwroot'),
 'xo':('XOGame','web')}
manifest=[]
for demo,(name,folder) in sources.items():
 source=workspace/name/folder;target=portfolio/'demos'/demo
 if target.exists():shutil.rmtree(target)
 shutil.copytree(source,target)
 for p in source.rglob('*'):
  if p.is_file():manifest.append({'project':name,'source':str(p.relative_to(workspace/name)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
 for p in target.glob('*.html'):
  s=p.read_text(encoding='utf-8-sig')
  if demo in ['commerce','tasks']:s=s.replace('<head>','<head><script>window.PORTFOLIO_ONLY=true;</script>',1)
  p.write_text(s)
source=workspace/'Weather-Application/src/app';target=portfolio/'demos/weather';target.mkdir(parents=True,exist_ok=True)
for folder in ['css','js']:
 dest=target/folder
 if dest.exists():shutil.rmtree(dest)
 shutil.copytree(source/'wwwroot'/folder,dest)
 for p in (source/'wwwroot'/folder).rglob('*'):
  if p.is_file():manifest.append({'project':'Weather-Application','source':str(p.relative_to(workspace/'Weather-Application')),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
view=source/'Views/Home/Index.cshtml';text=view.read_text().replace('@{ Layout = null; }','').replace('href="/css/','href="css/').replace('src="/js/','src="js/').replace('href="/"','href="./"')
(target/'index.html').write_text(text)
manifest.append({'project':'Weather-Application','source':'src/app/Views/Home/Index.cshtml','sha256':hashlib.sha256(view.read_bytes()).hexdigest()})
(portfolio/'demos/SOURCES.json').write_text(json.dumps(manifest,indent=2)+'\n')
(portfolio/'demos/README.md').write_text('# Interactive project previews\n\nCommerce and tasks are explicitly local demonstrations; account actions point back to source in this static showcase. Weather offers an opt-in sample and public provider lookup. XO is a playable browser edition. No backend, credentials or private projects are copied.\n\nRegenerate from sibling project checkouts with `python tools/sync_demos.py --workspace /path/to/checkouts`. `SOURCES.json` records input-file hashes.\n')
print('Synced four public frontend demonstrations.')
