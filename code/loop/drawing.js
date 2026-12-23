// ExcalidrawAutomate projection. Called with the checked results.json, a
// fresh EA instance targeting the view and the previous scene's elements.
// Returns the new scene without touching the live view.
(t, report, previous) => {
 const ink='#203449', blue='#185993', violet='#6941a5', green='#087758',
       amber='#a34e14', grey='#485e72', teal='#086d77', faint='#b8cbd8'
 const white='#ffffff', sky='#edf6ff', lilac='#f5f0ff', leaf='#e6f8ef',
       sand='#fff4e3', mint='#e7f8f8', smoke='#f3f6f9'
 const labels=new Map(previous.filter(e=>e.type==='text').map(e=>[e.text,e]))
 const used=new Set(), get=k=>t.getElement(k), bounds=[], small=[]
 const style=(c,w=2,bg='transparent',dash=false)=>Object.assign(t.style,{
   strokeColor:c,backgroundColor:bg,strokeWidth:w,fillStyle:'solid',fontFamily:5,
   roughness:1,strokeStyle:dash?'dashed':'solid',roundness:{type:3}})
 const T=(x,y,s,size=22,c=ink,max=490)=>{
   style(c); t.style.fontSize=size
   const old=labels.get(s)?.id, id=old&&!used.has(old)?old:undefined
   if(id)used.add(id)
   const k=t.addText(x,y,s,{textAlign:'center'},id),e=get(k)
   if(e.width>max){
     const f=max/e.width
     e.fontSize*=f; e.width*=f; e.height*=f
   }
   if(e.fontSize<17)small.push([s,e.fontSize])
   e.x=x-e.width/2;e.y=y-e.height/2
   return k
 }
 const linkTo=(id,file,heading='')=>{
   get(id).link='[[code/loop/'+file+'.md'+(heading?'#'+heading:'')+']]'
   return id
 }
 const nav=(x,y,s,file,heading='',c=blue,size=22,w=480)=>
    linkTo(T(x,y,s,size,c,w),file,heading)
 const L=(pts,c=faint,w=1)=>{style(c,w);return t.addLine(pts)}
 const B=(x,y,w,h,c,bg,id,dash=false,weight=2)=>{
   style(c,weight,bg,dash);return t.addRect(x-w/2,y-h/2,w,h,id)
 }
 const group=fn=>{
    const ids=new Set(t.getElements().map(e=>e.id))
    const result=fn()
    const items=t.getElements().filter(e=>!ids.has(e.id))
    t.addToGroup(items.map(e=>e.id))
    if(result)bounds.push([result,items.filter(e=>e.type==='text').map(e=>e.id)])
    return result
 }
 const A=(u,v,sp,ep,c=blue,w=2,mid=[],both=false,dashed=false)=>{
   const point=(k,[x,y])=>{const b=get(k);return [b.x+x*b.width+(x===0?-7:x===1?7:0),b.y+y*b.height+(y===0?-7:y===1?7:0)]}
   style(c,w,'transparent',dashed)
   const id=t.addArrow([point(u,sp),...mid,point(v,ep)],{startObjectId:u,endObjectId:v,
      startFixedPoint:sp,endFixedPoint:ep,startBindMode:'orbit',endBindMode:'orbit'})
   const a=get(id);a.startArrowhead=both?'arrow':null;a.endArrowhead='arrow'
   if(mid.length>1)a.roundness=null
   return id
 }
 const down=(u,v,c=blue,w=2)=>A(u,v,[.5,1],[.5,0],c,w)
 const right=(u,v,c=blue,w=2)=>A(u,v,[1,.5],[0,.5],c,w)
 const left=(u,v,c=blue,w=2)=>A(u,v,[0,.5],[1,.5],c,w)
 const box=(x,y,w,h,title,lines,c=grey,bg=smoke,size=30)=>group(()=>{
   const k=B(x,y,w,h,c,bg), top=y-h/2
   T(x,top+36,title,size,c,w-30)
   const lh=(h-66)/lines.length
   lines.forEach((s,i)=>T(x,top+58+(i+.5)*lh,s,22,ink,w-35))
   return k
 })
 const section=(x,y,title,c=grey,w=510)=>{T(x,y,title,30,c,w);L([[x-w/2,y+31],[x+w/2,y+31]],c)}
 const names=['Awareness','Sensemaking','Intent','Reflection','Success Criteria',
   'Gap Analysis','Exploration','Evaluation','Decision','Planning','Execution']
 const code=n=>String(n).padStart(2,'0')
 const title=n=>code(n)+'   '+names[n-1]
 const index=s=>names.includes(s)?code(names.indexOf(s)+1):s
 const routes=report.Loop.routes
 const observed=new Set()
 const to=(event,from)=>{
   const row=routes[event]?.find(([a])=>a===from)
   if(!row)throw Error('Missing route: '+from+' / '+event)
   observed.add(event+'|'+from)
   return index(row[1])
 }
 const route=(src,s)=>s.split(' / ').map(block=>{
   const events=block.split(' '),targets=new Set(events.map(e=>to(e,src)))
   if(targets.size!==1)throw Error('Different destinations: '+block)
   return events.join(' · ')+' → '+[...targets][0]
 }).join('     ')
 const frame=B(1770,1300,3470,2200,'#8297aa','transparent',undefined,true,2)
 T(335,79,'The Loop',63,ink)
 T(335,147,'One pattern at every level of abstraction',23,grey,600)
 nav(752,97,'Flowcharts  ↗','Flowcharts','',blue,29,318)
 nav(2781,97,'Coverage  ↗','Coverage','',teal,29,300)
 T(3200,75,'System Boundary',32,grey)
 T(3200,133,'What belongs inside depends on the observer.',22,grey,625)
 const env=box(1770,99,1140,158,'Environment',[
    'What am I part of?     •     Effects of action meet independent change.',
    'Other Actors, other Loops and this Loop can all change what I notice.'
 ],teal,mint,34)
 T(632,235,'Entry Point   •   Start where Awareness arises.',22,blue,615)
 T(2902,235,'Effects   •   Intended, unintended or absent',22,blue,615)
 T(1770,247,'Feedback',34,teal)
 T(1770,297,'What changed? What else changed?',23,ink,740)
 const stages={}
 const stage=(n,y,question,idea,rows)=>{
   const x=n<=6?970:2570,w=610,h=n<=6?274:300
   const top=y-h/2, key=title(n),old=labels.get(key)
   const id=old&&previous.find(e=>e.type==='rectangle'&&e.groupIds.some(g=>old.groupIds.includes(g)))?.id
   const c=n===4?violet:n===6?green:n===9?amber:blue
   stages[n]=group(()=>{
     const k=B(x,y,w,h,c,n===4?lilac:n===6?leaf:n===9?sand:sky,id,false,3)
     T(x,top+36,key,36,c,395)
     nav(x-246,top+36,'Flow ↗','Flowcharts',names[n-1],blue,20,89)
     nav(x+246,top+36,'Rules ↗','Transitions',code(n)+' '+names[n-1],teal,20,89)
     T(x,top+85,question,25,ink,575)
     T(x,top+126,idea,21,c,570)
     L([[x-273,top+151],[x+273,top+151]],faint)
     const span=(h-165)/rows.length
     rows.forEach((row,i)=>T(x,top+157+(i+.5)*span,route(names[n-1],row),21,ink,574))
     return k
   })
 }
 stage(1,430,'What am I becoming aware of?','Perceive before interpreting.',['Notice'])
 stage(2,774,'What does this mean?','Meaning comes before relevance.',[
    'Observe / Want Reframe','Question Validate / Verify','Ignore / Defer'])
 stage(3,1118,'What do I even want?','A material revision invalidates the old review.',[
    'Formulate','NeedInput / Clarify'])
 stage(4,1462,'Is this really what I want? Why?','Purpose   •   Alignment   •   Conflict',[
    'Affirm Conflict Reconsider Misses / Fits','Investigate / Reinterpret / Revise','Postpone / Decline'])
 stage(5,1806,'What must be true, and how would I know?','Contract  +  Proof',[
    'Define','Why / MissingBasis'])
 stage(6,2150,'What stands between what is and what I want?','Missing evidence is not a failed Contract.',[
    'Gap TradeOff / Match','Unknown / RepairCriteria','Satisfy'])
 stage(7,2150,'How could I get what I want?','Include inaction, transfer and stopping.',[
    'Options','RethinkGap / SeekOptions'])
 stage(8,1720,'What are the consequences of each option?','Compare effects on every affected Intent.',[
    'Compared / Alternatives','Uncertain / NewConflict'])
 stage(9,1290,'Which path do I choose, and why?','Resolve conflicts and accept trade-offs.',[
    'Proceed / Inaction / Wait','ChangeIntent / CompareAgain','Reject / Stop'])
 stage(10,860,'What do I have to do to get there?','Order actions, prerequisites and dependencies.',[
    'Ready / Dependency','Infeasible / Reprice'])
 stage(11,430,'What do I actually do?','Check Authority again before acting.',[
    'Act Partial Failed','Replan'])
 for(let n=1;n<6;n++)down(stages[n],stages[n+1],n===3?violet:blue,3)
 for(let n=7;n<11;n++)A(stages[n],stages[n+1],[.5,0],[.5,1],blue,3)
 A(stages[11],env,[.5,0],[1,.5],teal,3,[[2570,99]])
 A(env,stages[1],[0,.5],[.5,0],teal,3,[[970,99]])
 T(1130,1290,'Required',22,violet,240)
 T(2740,1075,'If I proceed',22,blue,270)
 A(stages[6],stages[7],[.5,1],[.5,1],blue,3,[[970,2360],[2570,2360]])
 T(1770,2326,'A gap or an unresolved trade-off remains.',23,blue,790)

 // The two questions are paths through the same Stages, not new Stages.
 const verification=box(1770,460,758,220,'Verification',[
   'Did I get what I specified?', '11 → 01 → 02 → 06     •     Compare with Success Criteria.',
   'Requires a reviewed Intent and current Success Criteria.'
 ],green,leaf,32)
 const validation=box(1770,735,758,220,'Validation',[
   'Did I get what I actually wanted?', '11 → 01 → 02 → 04     •     Compare with Intent.',
   'A fulfilled Contract can still miss the purpose.'
 ],violet,lilac,32)
 A(stages[2],verification,[1,.23],[0,.5],green,2,[[1330,700],[1330,460]])
 A(stages[2],validation,[1,.67],[0,.9],violet,2)
 T(1770,900,'Both checks must concern the same outcome.',24,teal,770)
 T(1770,946,'Either can come first. New evidence invalidates old results.',21,grey,775)
 section(1770,1025,'Loop State',ink,775)
 const active=box(1770,1165,660,150,'Active',[
   'A Stage says what I am doing.',
   'A Loop State says whether I can continue.'
 ],blue,sky)
 const deferred=box(1556,1422,360,196,'Deferred',[
   'I choose to return later.', '02 · 04 · 09',route('Deferred','Resume')
 ],grey,smoke)
 const blocked=box(1984,1422,360,196,'Blocked',[
   'A prerequisite is missing.', 'Dependency or Seam',route('Blocked','Unblock')
 ],grey,smoke)
 A(active,deferred,[.2,1],[.5,0],grey)
 A(active,blocked,[.8,1],[.5,0],grey)
 const dismiss=box(1770,1650,675,154,'Dismissed',[
   '02 Ignore   •   04 Decline   •   09 Reject',
   'Never committed. There is nothing to unwind.'
 ],grey,white)
 A(active,dismiss,[.5,1],[.5,0],grey)
 T(1770,1794,'Outcome ≠ closure',31,ink)
 T(1770,1846,'Settle outstanding obligations, transfers and notices first.',21,grey,775)
 const achieved=box(1556,1996,358,203,'Achieved',[
    'Verified and validated.', 'No unresolved conflict.',route('Achieved','Reopen')
 ],green,leaf)
 const stopping=box(1984,1996,358,203,'Abandoning',[
    '09 chose to stop.', 'Resolve the consequences.', 'New obligations: MoreDue'
 ],amber,sand)
 const done=box(1556,2220,358,118,'Completed',['Success, nothing due.'],green,leaf)
 const stopped=box(1984,2220,358,118,'Abandoned',['Stopped, nothing due.'],amber,sand)
 A(stages[6],achieved,[1,.28],[0,.8],green,2,[[1327,2090],[1327,2057]])
 A(stages[9],stopping,[0,.53],[1,.48],amber,2,[[2212,1299],[2212,1992]])
 down(achieved,done,green);down(stopping,stopped,amber)
 for(const [src,k,verb,c,x] of [['Achieved',done,'Close',green,1556],['Abandoning',stopped,'Release',amber,1984]]){
   if(to('Settle',src)!==src||to(verb,src)!==getText(k))throw Error(src)
   T(x+86,2129,verb,20,c,154)
 }
 function getText(id){return get(bounds.find(b=>b[0]===id)[1][0]).text}

 // Contextual influences (left) and recursion (right) share the same Loop.
 const ctx=box(325,430,505,245,'Context',[
   'What is relevant to me right now?',
   'Memory · Environment · Intent',
   'Constraints · Perspective',
   'Relevance changes with the situation.'
 ],teal,mint)
 const memory=box(325,770,505,245,'Memory',[
   'What do I retain across iterations?',
   'Knowledge · Beliefs · Assumptions',
   'Experience · Decisions · Evidence',
   'Available to every Stage.'
 ],teal,mint)
 const learn=box(325,1105,505,245,'Learning',[
   'What do I now do differently?',
   'Experience can change a belief,',
   'a criterion, an Intent or the method.',
   'Retention alone is not Learning.'
 ],teal,mint)
 right(ctx,stages[1],teal)
 A(memory,ctx,[.5,0],[.5,1],teal)
 A(learn,memory,[.5,0],[.5,1],teal,2,[],true)
 A(stages[2],memory,[0,.5],[1,.5],teal,2,[],true,true)
 const meta=box(325,1440,505,245,'Meta-Loop',[
   'The method itself becomes the subject.',
   'An Actor runs the same Loop on it.',
   'Adopt a tested change, retain it and',
   'notify the original Loop via Awareness.'
 ],violet,lilac)
 A(meta,learn,[.5,0],[.5,1],violet)
 A(stages[4],meta,[0,.5],[1,.59],violet,2,[],true,true)
 const actor=box(325,1785,505,310,'Agency   •   Actor',[
   'Who acts at this Stage?',
   'Capability   •   What can I do?',
   'Authority   •   What may I do?',
   'Responsibility   •   What do I own?',
   'Autonomy   •   May I decide alone?',
   'Otherwise I need current consent.'
 ],grey,smoke)
 const seam=box(325,2150,505,286,'Interaction   •   Seam',[
   'What do we promise each other?',
   'Communication · Coordination',
   'Delegation · Collaboration',
   'At any Stage, inside or outside.',
   'Responsibility changes only on acceptance.'
 ],grey,smoke)
 A(actor,seam,[.5,1],[.5,0],grey,2,[],true)
 A(seam,stages[6],[1,.5],[0,.5],grey,2,[],true,true)
 T(325,2350,'Actors can differ by Stage.',21,grey)
 section(3215,319,'Loop Graph',violet,485)
 const holon=T(3215,396,'Holon  ·  A whole within a larger whole',22,violet,500)
 get(holon).link='https://falkeysen.com/writing/every-part-is-a-whole/'
 T(3215,447,'Bidirectional Recursion',25,ink,490)
 const pa=box(3082,565,232,133,'Parent Loop A',['Intent A'],violet,lilac,23)
 const pb=box(3348,565,232,133,'Parent Loop B',['Intent B'],violet,lilac,23)
 const child=box(3215,860,493,164,'Shared Child Loop',[
    'One action can serve both Intents.',
    'Each Loop has its own lifecycle.'
 ],violet,lilac,29)
 A(pa,child,[.5,1],[.23,0],violet,2,[],true)
 A(pb,child,[.5,1],[.77,0],violet,2,[],true)
 T(3215,699,'↑ Why?    How? ↓',19,violet,212)
 A(stages[10],child,[1,.5],[0,.5],violet,2,[],false,true)
 const why=box(3215,1140,505,253,'Upward Recursion',[
    '04   •   What do I want this for?',
    'Discover a Parent Loop.',
    'Purpose edges cannot form cycles.',
    'Feedback may travel in either direction.'
 ],violet,lilac,28)
 const how=box(3215,1450,505,238,'Downward Recursion',[
    '10   •   What does this require?',
    'A planned action can become a Child.',
    'Recursion creates a Loop.',
    'Delegation changes who acts.'
 ],violet,lilac,28)
 A(child,why,[.5,1],[.5,0],violet,2,[],true,true)
 A(why,how,[.5,1],[.5,0],violet,2,[],true,true)
 const conflict=box(3215,1777,505,290,'Intent Conflict',[
    '04   Identify competing purposes.',
    '07   Which options serve both Intents?',
    '08   What changes for each Intent?',
    '09   Which trade-offs do I accept?',
    'Stop is a Decision, not a doubt.'
 ],amber,sand)
 A(conflict,stages[8],[0,.3],[1,.5],amber,2,[],false,true)
 const impact=box(3215,2150,505,290,'When a dependency changes',[
    'Notify affected Loops across the Seam.',
    '01 Awareness → 02 Sensemaking',
    'Reassess each purpose independently.',
    'Losing a Parent never cancels a Child.',
    'Stopping can require its own Loop.'
 ],teal,mint,26)
 A(conflict,impact,[.5,1],[.5,0],teal,2,[],false,true)
 T(3215,2350,'No automatic cascade.',21,teal)
 for(const name of names.slice(1)){
   if(to('Changed',name)!=='01'||to('BlockedBySeam',name)!=='Blocked')throw Error('interrupt '+name)
 }
 const events=Object.keys(routes)
 if(observed.size!==Object.values(routes).flat().length)throw Error('Unmapped route')
 L([[95,2464],[3445,2464]],faint,2)
 const foot=(x,head,a,b,c)=>{
   T(x,2522,head,29,c,1000);T(x,2578,a,23,ink,1035);T(x,2620,b,22,ink,1035)
 }
 foot(592,'Principle   •   Every Intent requires Reflection.',
    'A review is valid only for the current Intent.',
    'It can take a moment or a full Loop. The requirement stays the same.',violet)
 foot(1770,'Transition   •   What lets me move?',
    'At 02 to 11: Changed → 01    •    BlockedBySeam → Blocked',
    'Repeat only with a new input, interpretation, assessment or option.',blue)
 foot(2948,'Path   •   Which Stages do I follow, and why?',
    'Solid blue: one possible route. Read each event → destination.',
    'Dashed links show relationships, not additional Stages.',grey)
 // Link the actual outcomes as well as the questions behind them.
 const parts=k=>bounds.find(([id])=>id===k)[1]
 for(const k of [deferred,blocked,achieved,stopping]){
   const [heading,...lines]=parts(k)
   linkTo(heading,'Flowcharts',getText(k))
   linkTo(lines.at(-1),'Transitions',getText(k))
 }
 for(const k of [done,stopped,dismiss])linkTo(parts(k)[0],'Flowcharts','Scope')
 linkTo(parts(active)[0],'Flowcharts')
 linkTo(parts(verification)[0],'Flowcharts','Execution and feedback')
 linkTo(parts(validation)[0],'Transitions','Witness paths')
 linkTo(parts(meta)[0],'Flowcharts','Adopting a method')
 linkTo(parts(child)[0],'Flowcharts','One action, two purposes')
 linkTo(parts(conflict)[0],'Flowcharts','An unexpected conflict')
 linkTo(parts(seam)[0],'Flowcharts','One receipt is not enough')
 linkTo(parts(actor)[0],'Coverage','Loop States und Beziehungen')
 linkTo(parts(impact)[0],'Coverage','Loop States und Beziehungen')

 L([[95,2680],[3445,2680]],faint,2)
 T(1770,2735,'What carries over when the Loop changes course?',34,ink,1330)
 T(1770,2789,'Choose Flow to see the routes or Rules to check when you can take them. The examples below show why it matters.',22,grey,1690)
 // A heading identifies the scope. The three-Loop capacity limit and the
 // two receipts are local agreements, not universal core transitions.
 const rule=(x,scope,name,c,bg,lines,caption,file,heading)=>group(()=>{
   const k=B(x,3016,657,350,c,bg)
   T(x,2874,scope,21,c,611)
   T(x,2923,name,30,ink,605)
   L([[x-284,2957],[x+284,2957]],faint)
   lines.forEach((s,i)=>T(x,2986+i*39,s,22,ink,615))
   nav(x,3154,caption+'  ↗',file,heading,c,22,610)
   return k
 })
 rule(386,'11 Execution   •   Meta-Loop','Method Trial',violet,lilac,[
   'Did I actually use the method?',
   'After Act, verify and validate the same result',
   'without interruption. After Completed, I can',
   'adopt the method if relevant and notify its Loop.'
 ],'Adopt after a trial','Flowcharts','Adopting a method')
 rule(1078,'04 Reflection   •   08 Evaluation   •   09 Decision','Conflict Persistence',amber,sand,[
   'An open conflict blocks Decline, Match and Satisfy.',
   'Revise, Wait and CompareAgain keep it open.',
   'Only Proceed, Inaction, ChangeIntent, Reject',
   'or Stop at Decision can resolve it.'
 ],'An unexpected conflict','Flowcharts','An unexpected conflict')
 rule(1770,'08 Evaluation   •   Shared Child Loop','Impact Assessment',violet,lilac,[
   'Compare each option with doing nothing.',
   'For A and B: Supports, Neutral or Undermines.',
   'Unknown is not Neutral. Reassess both Intents',
   'for each option. Harm requires an open conflict.'
 ],'One action, two purposes','Flowcharts','One action, two purposes')
 rule(2462,'09 Decision   •   Shared Child Loop','Obligations',green,leaf,[
   'Here, Proceed renews two promises to report.',
   'Each Parent acknowledges the Child’s report.',
   'ReceiptA and ReceiptB can arrive in either order.',
   'Both must arrive before Settle, even after Stop.'
 ],'One receipt is not enough','Flowcharts','One receipt is not enough')
 rule(3154,'10 Planning   •   11 Execution   •   Scenario','Resource Contention',teal,mint,[
   'Two Parents and their Child share one slot.',
   'Ready reserves it. Act releases it.',
   'If A holds the slot, B must wait.',
   'Each Parent still decides whether to continue.'
 ],'Three Loops sharing one slot','Coverage','Loop States und Beziehungen')
 nav(349,3273,'Flowcharts   ·   Routes and examples','Flowcharts','',blue,25,550)
 nav(1032,3273,'Transition reference   ·   '+events.length+' named events','Transitions','',teal,23,641)
 nav(1758,3273,'Model and checks   ·   Quint + Lean','README','',teal,24,603)
 nav(2405,3273,'Coverage   ·   Open questions','Coverage','Unresolved',amber,24,596)
 nav(3098,3273,'Verification plan','Plan','',grey,25,547)
 return {elements:t.getElements(),bounds,small,stages,observed:observed.size}
}
