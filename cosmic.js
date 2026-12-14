(() => {
 const canvas=document.getElementById('cosmic-stars');if(!canvas)return;
 const ctx=canvas.getContext('2d');if(!ctx)return;
 const hero=canvas.closest('.cosmic-hero'),button=document.getElementById('star-boost');
 const reduced=matchMedia('(prefers-reduced-motion: reduce)');let width=0,height=0,dpr=1,stars=[],frame=0,last=0,inView=true,boost=false;
 let seed=42;const random=()=>{seed=(seed*16807)%2147483647;return(seed-1)/2147483646;};
 const enabled=()=>document.documentElement.dataset.motion!=='off'&&!reduced.matches;
 const makeStars=()=>{seed=42;stars=Array.from({length:width<700?65:120},()=>({x:random()*width,y:random()*height,r:.3+random()*.65,a:.12+random()*.45,v:.12+random()*.3,phase:random()*6.28}));};
 const paint=(time=0,advance=false)=>{ctx.clearRect(0,0,width,height);for(const star of stars){if(advance){star.x+=star.v*(boost?5:1);if(star.x>width+3)star.x=-3;}const insideHorizon=width<750?Math.hypot((star.x-width*.63)/(width*.34),(star.y-245)/125)<1:Math.hypot(star.x-width*.77,star.y-height*.51)<height*.29;if(insideHorizon)continue;const alpha=star.a*(.82+Math.sin(time*.00045+star.phase)*.18);ctx.fillStyle=`rgba(222,226,234,${alpha})`;ctx.beginPath();ctx.arc(star.x,star.y,star.r,0,Math.PI*2);ctx.fill();if(boost){ctx.strokeStyle=`rgba(218,200,167,${alpha*.25})`;ctx.lineWidth=.5;ctx.beginPath();ctx.moveTo(star.x,star.y);ctx.lineTo(star.x-star.v*12,star.y);ctx.stroke();}}};
 const tick=time=>{frame=0;if(!enabled()||!inView||document.hidden)return;if(time-last>24){paint(time,true);last=time;}frame=requestAnimationFrame(tick);};
 const sync=()=>{button.disabled=!enabled();button.querySelector('span').textContent=enabled()?(boost?'Faster drift':'Star drift'):'Motion paused';if(frame)cancelAnimationFrame(frame);frame=0;if(enabled()&&inView&&!document.hidden)frame=requestAnimationFrame(tick);else paint();};
 const resize=()=>{const rect=hero.getBoundingClientRect();width=rect.width;height=rect.height;dpr=Math.min(devicePixelRatio||1,1.5);canvas.width=Math.round(width*dpr);canvas.height=Math.round(height*dpr);ctx.setTransform(dpr,0,0,dpr,0,0);makeStars();paint();};
 button.addEventListener('click',()=>{boost=!boost;button.setAttribute('aria-pressed',String(boost));sync();});
 const observer=new IntersectionObserver(entries=>{inView=entries[0].isIntersecting;sync();},{threshold:0});observer.observe(hero);
 new MutationObserver(sync).observe(document.documentElement,{attributes:true,attributeFilter:['data-motion']});
 addEventListener('resize',resize);document.addEventListener('visibilitychange',sync);reduced.addEventListener('change',sync);
 if(matchMedia('(pointer:fine)').matches){hero.addEventListener('pointermove',event=>{if(!enabled())return;const r=hero.getBoundingClientRect();hero.style.setProperty('--scene-x',((event.clientX-r.left)/r.width-.5)*-7+'px');hero.style.setProperty('--scene-y',((event.clientY-r.top)/r.height-.5)*-5+'px');},{passive:true});hero.addEventListener('pointerleave',()=>{hero.style.setProperty('--scene-x','0px');hero.style.setProperty('--scene-y','0px');});}
 resize();sync();
})();
