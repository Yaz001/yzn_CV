(() => {
  const root = document.documentElement;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)');
  let saved; try { saved = localStorage.getItem('yazan-motion'); } catch {}
  let motion = saved ? saved === 'on' : !reduce.matches;
  const toggle = document.querySelector('.motion-toggle');
  const applyMotion = () => { root.dataset.motion = motion ? 'on' : 'off'; toggle?.setAttribute('aria-pressed', String(motion)); toggle?.setAttribute('aria-label', motion ? 'Pause animation' : 'Enable animation'); if(toggle) { toggle.textContent = '';  toggle.title = motion ? 'Pause animation' : 'Enable animation'; } };
  applyMotion();
  toggle?.addEventListener('click', () => { motion = !motion; applyMotion(); try { localStorage.setItem('yazan-motion', motion ? 'on' : 'off'); } catch {} });
  reduce.addEventListener('change', event => { if(event.matches) { motion = false; applyMotion(); } });
  if ('IntersectionObserver' in window) { root.classList.add('motion-ready'); const observer = new IntersectionObserver(entries => { for(const entry of entries) if(entry.isIntersecting) { entry.target.classList.add('revealed'); observer.unobserve(entry.target); } }, {threshold: 0.06}); document.querySelectorAll('[data-reveal]').forEach(el => observer.observe(el)); }
  const progress = document.querySelector('.reading-progress i');
  const updateProgress = () => { if(progress) { const distance = document.documentElement.scrollHeight - innerHeight; progress.style.transform = `scaleX(${distance > 0 ? scrollY / distance : 0})`; } };
  addEventListener('scroll', updateProgress, {passive: true}); addEventListener('resize', updateProgress); updateProgress();
  const flows = {
    api: {file:'request-flow / illustration', title:'One request. A considered path.', nodes:['Receive input','Validate contract','Return a clear result']},
    mobile: {file:'flutter-flow / illustration', title:'A useful flow, close to the user.', nodes:['Capture an action','Update local state','Render the next view']},
    integration: {file:'integration-flow / illustration', title:'Make the handoff dependable.', nodes:['Map the partner contract','Check the edge cases','Document the handoff']}
  };
  let run = 0;
  const status = document.querySelector('#lab-status');
  const route = [...document.querySelectorAll('[data-node]')];
  const runButton = document.querySelector('.lab-run');
  const reset = () => { run++; route.forEach(el => el.classList.remove('active','done')); if(runButton) runButton.disabled = false; if(status) status.textContent = 'Explore the sequence'; document.querySelector('.systems-lab')?.classList.remove('running'); };
  document.querySelectorAll('[data-lab]').forEach(button => button.addEventListener('click', () => { reset(); document.querySelectorAll('[data-lab]').forEach(el => el.setAttribute('aria-pressed',String(el===button))); const flow = flows[button.dataset.lab]; document.querySelector('#lab-file').textContent=flow.file; document.querySelector('#lab-title').textContent=flow.title; flow.nodes.forEach((text,i) => {document.querySelector(`#lab-node-${i}`).textContent=text;}); }));
  runButton?.addEventListener('click', async () => { reset(); const token=run; runButton.disabled=true; document.querySelector('.systems-lab').classList.add('running'); for(let i=0;i<route.length;i++) { if(token!==run)return; route[i].classList.add('active'); status.textContent=`${i+1} / ${route[i].querySelector('b').textContent}`; if(motion)await new Promise(resolve=>setTimeout(resolve,520)); if(token!==run)return; route[i].classList.remove('active'); route[i].classList.add('done'); } status.textContent='Illustration complete'; runButton.disabled=false; document.querySelector('.systems-lab').classList.remove('running'); });
  const depth = {
    api: ['CONTRACTS BEFORE COMPLEXITY','Connect systems with intent.','Define the request and response, handle authentication, then test the paths where real integrations tend to break.',['ASP.NET Core, REST and SOAP integrations','JWT, OAuth 2.0 and certificate-based security as required','Swagger, Postman, partner documentation and UAT']],
    mobile: ['THE USER IS THE STARTING POINT','Make the next step feel natural.','Connect mobile screens, application state and services around a focused workflow. Wuduh explores that approach through a personal local-first finance app.',['Flutter and Dart interfaces for phone-sized experiences','Local state, account-aware ledgers and on-device parsing in Wuduh','Professional delivery of three customer-facing mobile / mPOS applications']],
    delivery: ['OWN THE DETAILS AFTER RELEASE','Follow the work into real use.','Software delivery continues through testing, documentation and the issues that appear after a release. My experience includes live integration support and technical coordination.',['Requirements, integration testing, UAT and release support','Transaction-log analysis and troubleshooting for live integrations at two banks','An independently developed payment SDK adopted by an external company']]
  };
  document.querySelectorAll('[data-expertise]').forEach(button=>button.addEventListener('click',()=>{document.querySelectorAll('[data-expertise]').forEach(el=>el.setAttribute('aria-pressed',String(el===button)));const item=depth[button.dataset.expertise];document.querySelector('#expertise-label').textContent=item[0];document.querySelector('#expertise-title').textContent=item[1];document.querySelector('#expertise-description').textContent=item[2];document.querySelector('#expertise-points').replaceChildren(...item[3].map(text=>{const li=document.createElement('li');li.textContent=text;return li;}));}));
  const dialog=document.querySelector('#screen-dialog');
  document.querySelectorAll('[data-screen]').forEach(button=>button.addEventListener('click',()=>{const source=button.querySelector('img');const image=document.querySelector('#screen-full');image.src=source.src;image.alt=source.alt;document.querySelector('#screen-dialog-title').textContent=button.querySelector('b').textContent;dialog.showModal();}));
  document.querySelector('#close-screen')?.addEventListener('click',()=>dialog.close());
  dialog?.addEventListener('click',event=>{if(event.target===dialog)dialog.close();});
})();
