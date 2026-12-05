// PC幅（1024px以上）だけ: 案5 ウィジェット分割（pc/5 から移植）。スマホ幅では何もしない
const pcDash=()=>{const s=pcSum(),stp=o=>o.st;return `<div class="bt">
<section class="wd"><div class="wh">サービス ${D.pts.length}件<span>期限が近い順</span></div><div class="mg">${pcSort().map(p=>{const d=days(p.exp),hot=d!==null&&d<=30;
return `<button class="mc${hot?' hot':d===null?' calm':''}" data-pt="${p.id}" aria-haspopup="dialog"><div class="t">${pcLg(p,22)}<span>${esc(p.short)}</span></div><div class="num">${n(p.bal)}<small>${esc(p.unit)}</small></div><div class="x">${hot?`<b>あと${d}日</b><span>${n(p.expAmt)}${esc(p.unit)}失効</span>`:d===null?'期限なし':md(p.exp)+'まで'}</div></button>`}).join('')}</div></section>
<section class="wd"><div class="wh">失効分の充当提案<span><a href="#swap" data-go="swap">交換へ</a></span></div>${D.fill.map(f=>`<div class="wr"><div class="m"><b>${esc(P(f.p).short)} ${n(f.amt)}${esc(P(f.p).unit)}</b><small>${esc(f.how)}</small></div><span class="chip warn">${esc(f.by)}まで</span></div>`).join('')}</section>
<section class="wd"><div class="wh">自動収穫 ${s.on}/${D.jobs.length}本<span>今日の収穫 ${s.done}/${D.tasks.length}・<a href="#harvest" data-go="harvest">収穫へ</a></span></div>${D.jobs.map(j=>`<div class="wr${j.on?'':' off'}"><div class="m"><b>${esc(j.name)}</b><small>${esc(j.at)}・前回 ${esc(j.last)}・<span class="${j.ok?'':'ng'}">${esc(j.got)}</span></small></div>${!j.on?'<span class="chip">お休み</span>':j.ok?'':'<span class="chip warn">要確認</span>'}</div>`).join('')}</section>
<section class="wd"><div class="wh">申し込み状況<span>特典 ${n(D.offers.reduce((a,o)=>a+o.bonus,0))}pt・<a href="#apply" data-go="apply">申し込みへ</a></span></div>${D.offers.map(o=>`<div class="wr"><div class="m"><b>${esc(o.name)}</b><small>還元率 ${esc(o.rate)}</small></div><span class="num">+${n(o.bonus)}<small>pt</small></span><span class="chip${o.st==='未申込'?'':' warn'}">${esc(o.st)}</span></div>`).join('')}</section></div>`};
const mq=matchMedia('(min-width:1024px)');
const pcSort=()=>[...D.pts.filter(p=>p.exp).sort((a,b)=>days(a.exp)-days(b.exp)),...D.pts.filter(p=>!p.exp)];
const pcInfo=p=>{const d=days(p.exp);return{p,d,hot:d!==null&&d<=30}};
const pcLg=(p,s)=>p.logo?`<img class="lg" src="${esc(p.logo)}" alt="" width="${s}" height="${s}" style="width:${s}px;height:${s}px">`:'';
const pcSum=()=>({total:D.pts.reduce((s,p)=>s+yen(p),0),done:D.tasks.filter(t=>t.done).length,on:D.jobs.filter(j=>j.on).length,ng:D.jobs.filter(j=>j.on&&!j.ok).length,hot:D.pts.filter(p=>pcInfo(p).hot).length});
const pcCard=p=>{const{d,hot}=pcInfo(p);return `<button class="cd${hot?' hot':d===null?' calm':''}" data-pt="${p.id}" aria-haspopup="dialog"><div class="nm"><p>${esc(p.name).split('／').map(s=>`<span>${s.replace(/^([A-Za-z]+)(?=[^\x00-\x7F])/,'$1</span><span>')}</span>`).join('／')}</p>${p.logo?`<img src="${esc(p.logo)}" alt="" width="30" height="30">`:''}</div><div class="num">${n(p.bal)}<small>${esc(p.unit)}</small></div><div class="yen">≒ ¥${n(yen(p))}</div><div class="ex">${hot?`<b>あと${d}日</b><span>${n(p.expAmt)}${esc(p.unit)}失効</span>`:d===null?'期限なし':`${md(p.exp)}まで`}<svg class="go" viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg></div></button>`};
function pcBar(){let b=$('#bar');
 if(!mq.matches){if(b){document.body.insertBefore($('#nav'),$('#about'));b.remove()}return}
 if(!b){b=document.createElement('div');b.id='bar';
  b.innerHTML='<div class="bi"><img class="logo" src="img/lockup.png" alt="しげっち" width="114" height="34"><div class="tot"><p>合計（円換算）</p><div class="num"></div></div><div class="acts"><button class="help reload" data-reload aria-label="最新に更新"><svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path d="M19.5 12a7.5 7.5 0 1 1-2.2-5.3"/><path d="M18.5 3.5v4h-4"/></svg></button><button class="help" data-about aria-label="このサービスについて">?</button></div></div>';
  document.body.prepend(b);$('.bi',b).insertBefore($('#nav'),$('.tot',b))}
 if(D)$('.tot .num',b).textContent='¥'+n(pcSum().total)}
const _d=V.dash;V.dash=()=>mq.matches?pcDash():_d();
const _go=go;go=(t,k)=>{_go(t,k);$('#main').dataset.t=t;pcBar()};
mq.addEventListener('change',()=>{if(D)go(tab,1)});
document.addEventListener('click',e=>{const a=e.target.closest('[data-go]');if(a){e.preventDefault();e.stopPropagation();go(a.dataset.go)}},true);
