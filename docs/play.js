const $ = id => document.getElementById(id);
const reduced = matchMedia('(prefers-reduced-motion: reduce)');
const explain = {
  meituan_dining_location:'Locate East Nanjing Road station.',
  meituan_dining_deals:'Look up meal packages within 2 km of the station.',
  xhs_search_notes:'Find public posts about Shanghai shengjian.',
  xhs_note_comments:'Read one page of comments on the nine-shop roundup.',
  meituan_restaurants:'Shortlist restaurants or bars and compare reported spend.',
  meituan_attractions:'Identify stops along the west shore of Erhai.',
  maps_text_search:'Match place names and street addresses in the selected city.',
  maps_search_detail:'Resolve the correct branches to coordinates.',
  maps_direction_bicycling:'Calculate cycling distance and time on both legs.',
  maps_direction_walking:'Repeat the same legs using walking directions.',
  maps_weather:'Compare local forecast highs and lows.',
  ctrip_activities:'Compare family activities, durations and starting prices.',
  ctrip_attractions:'Find walking-distance sights around the Bund.',
  ctrip_flights:'Compare Beijing to Shanghai economy search quotes.',
  ctrip_hotels:'Compare one room for two adults near the Bund.',
  rail12306_tickets:'Read adult fares and seat availability from VNP to AOH.',
  rail12306_transfers:'Compare the service number on each leg via Nanjing South.'
};
let active=0, view=0, raw=false, timer, matches=[];
function el(tag,text,cls){
  const n=document.createElement(tag);
  n.textContent=text;
  if(cls)n.className=cls;
  return n;
}
function library(){
  let terms=$('search').value.toLowerCase().match(/[\p{L}\d]+/gu)||[];
  terms=terms.filter(t=>!['find','in','a','the','show','me','near','and','for','to','i','can','where','is','are','of','with','on','what','how'].includes(t));
  matches=[];let last=-1;
  $('library').replaceChildren();
  cases.forEach((c,i)=>{
    const index=JSON.stringify(c).toLowerCase();
    if(!terms.every(t=>index.includes(t)||t.endsWith('s')&&index.includes(t.slice(0,-1))))return;
    matches.push(i);
    const g=Math.floor(i/5);
    if(last!==g)$('library').append(el('small',groups[g]));
    last=g;
    const b=el('button',c.title);
    b.prepend(el('span',String(i+1).padStart(2,'0')));
    b.setAttribute('aria-current',i===active?'true':'false');
    b.onclick=()=>choose(i);
    $('library').append(b);
  });
  $('count').textContent=matches.length;
  if(!matches.length)$('library').append(el('p','No replay found. Try a city, food or train.'));
}
function result(){
  const c=cases[active], [,indexes,answer]=c.views[view];
  const rows=Array.from(indexes,i=>c.rows[Number(i)]);
  const out=$('result');
  out.replaceChildren();
  $('switch').textContent=raw?'View cards':'View data';
  $('switch').setAttribute('aria-pressed',String(raw));
  if(raw){
    out.append(el('pre',JSON.stringify({format:'Edited replay',provider:c.source,tools:c.tools,selection:c.views[view][0],results:rows.map(([name,detail,value])=>({name,detail,value}))},null,2)));
    return;
  }
  for(const [name,detail,value] of rows){
    const r=el('div','','row');
    r.append(el('b',name),el('span',detail),el('strong',value));
    out.append(r);
  }
  out.append(el('p',answer,'answer'));
}
function replay(type=true){
  clearInterval(timer);
  $('stage').classList.remove('run');
  const q=cases[active].question;
  const finish=()=>{
    clearInterval(timer);
    $('question').textContent=q;
    $('play').textContent='Replay';
    result();
    void $('stage').offsetWidth;
    $('stage').classList.add('run');
  };
  if(!type||reduced.matches||raw){finish();return;}
  $('play').textContent='Skip →';
  $('result').replaceChildren(el('p','Replaying saved results…'));
  let i=0;
  $('question').textContent='▏';
  timer=setInterval(()=>{
    i+=2;
    if(i>=q.length)finish();
    else $('question').textContent=q.slice(0,i)+'▏';
  },22);
}
function choose(i,animate=true){
  active=(i+cases.length)%cases.length;
  const c=cases[active];
  view=0;raw=false;
  history.replaceState(null,'','#'+c.id);
  $('search').value='';
  library();
  const b=$('library').querySelector('[aria-current=true]');
  const nav=$('library');
  const delta=b.getBoundingClientRect(),box=nav.getBoundingClientRect();
  if(delta.bottom>box.bottom||delta.top<box.top)nav.scrollTop+=delta.top-box.top-48;
  if(delta.left<box.left||delta.right>box.right)nav.scrollLeft+=delta.left-box.left-6;
  $('title').textContent=c.title;
  $('city').textContent=c.city;
  $('kicker').textContent='Recorded demo   /   '+String(active+1).padStart(2,'0')+' of 20';
  $('source').textContent=c.source;
  $('trace').open=false;
  $('tools').textContent='How it works · '+c.tools.length+' MCP tool'+(c.tools.length>1?'s':'');
  $('steps').replaceChildren();
  c.tools.forEach(t=>{
    const step=el('div','');
    step.append(el('code',t),el('p',explain[t]));
    $('steps').append(step);
  });
  $('options').replaceChildren();
  c.views.forEach(([label],j)=>{
    const opt=el('button',label);
    opt.setAttribute('aria-pressed',String(j===0));
    opt.onclick=()=>{
      view=j;
      for(const btn of $('options').children)btn.setAttribute('aria-pressed',String(btn===opt));
      replay(false);
    };
    $('options').append(opt);
  });
  $('next').textContent=cases[(active+1)%cases.length].title+' →';
  replay(animate);
  if(animate&&$('stage').getBoundingClientRect().top<0)window.scrollTo(0,0);
}
$('search').oninput=library;
$('search').onkeydown=e=>{
  if(e.key==='Enter'&&matches.length){$('search').blur();choose(matches[0]);}
  if(e.key==='Escape'){$('search').value='';library();}
};
$('play').onclick=()=>{raw=false;replay($('play').textContent!=='Skip →');};
$('switch').onclick=()=>{raw=!raw;replay(false);};
$('prev').onclick=()=>choose(active-1);
$('next').onclick=()=>choose(active+1);
function openHash(){choose(Math.max(0,cases.findIndex(c=>c.id===location.hash.slice(1))),false);}
window.addEventListener('hashchange',openHash);
openHash();
