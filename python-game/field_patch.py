"""Bind the uploaded renderer to Python, replacing the old methods in memory."""
from textwrap import dedent

# 先找到指定的类或函数，再替换其中一段代码。前后两段照原样拼回去。
def between(source, anchor, begin, stop, code):
    start = source.index(begin, source.index(anchor))
    end = source.index(stop, start + len(begin))
    return source[:start] + dedent(code) + source[end:]

# 小游戏的判定在 festival.py，跟队、时钟、互动选择和导航在 field.py。这里负责接入场景。
def patch(source):
    source = between(source, 'var GR=class', 'press(){', '},KR=8,qR=', """
        press(){ PY.festival.slap(this) }
        update(dt){ PY.festival.cards_tick(this,dt) }
        showSlap(hit){
          this.hooks.slap(true,hit);
          this.cardHis.classList.remove('flip','shake');
          void this.cardHis.offsetWidth;
          this.cardHis.classList.add(hit ? 'flip' : 'shake');
          this.messageEl.textContent=Q(hit ? 'cards.flip' : 'cards.miss');
        }
        showCheat(){
          setTimeout(()=>{
            if(!this.done){
              this.hooks.say(Q('cards.cheat'));
              this.messageEl.textContent=Q('cards.cheat');
            }
          },700);
        }
        hint(){ this.messageEl.textContent=Q('cards.hint') }
        sayLose(){
          this.hooks.say(Q('cards.lose'));
          this.messageEl.textContent=Q('cards.lose');
        }
        setZone(from,to){ this.zone={from,to} }
        newRound(){ this.cardHis.classList.remove('flip','shake'); this.hooks.round?.() }
        finishCards(){ this.hooks.finish({me:this.me,him:this.him}) }
    """)
    source = between(source, 'JR=class{root;', 'get period(){', 'layoutLevel(){', """
        get period(){ return PY.festival.period(this.level,this.speed) }
    """)
    source = between(source, 'JR=class{root;', 'press(){', '},YR=[.2,.5,.8]', """
        press(){ PY.festival.tap(this) }
        update(dt){ PY.festival.rhythm_tick(this,dt) }
        message(key){ this.messageEl.textContent=Q(this.keys+'.'+key) }
        showRhyme(count){ this.rhymeEl.textContent=this.syllables.slice(0,count).join('，') }
        renderTrack(period){
          this.dots.forEach((dot,i)=>{
            const offset=(i*period-this.time)/(period*3);
            dot.style.left=(50+offset*50)+'%';
            dot.style.opacity=(offset<-.6||offset>1.05) ? '0' : '1';
          })
        }
    """)
    source = between(source, 'QR=class{root;', 'cupUnder(){', 'render(){', """
        cupUnder(){ return PY.festival.cup_under(this.spout) }
        press(){ PY.festival.pour(this) }
        message(key){ this.messageEl.textContent=Q('tea.'+key) }
    """)
    source = between(source, 'QR=class{root;', 'update(e){', '},$R=[{npc:', """
        update(dt){ PY.festival.tea_tick(this,dt) }
    """)
    source = between(source, 'Yz=class{trail=', 'reset(e,t,n){', 'join(e,t){', """
        reset(p,n,f){ PY.field.reset(this,p,n,f) }
        addPoint(p,n,d){ this.trail.push({p,n,d}) }
        push(p,n){ PY.field.push(this,p,n) }
        record(p,n){ PY.field.record(this,p,n) }
        sample(distance,p,n){ PY.field.sample(this,distance,p,n) }
        slot(i,p,n){ this.sample(1+i*Gz,p,n) }
        behind(extra,p,n){ this.sample(1+Math.max(0,this.size-1)*Gz+extra,p,n) }
    """)
    source = between(source, 'Yz=class{trail=', 'update(e,t){', '},Xz=`chaoshan:photo:v1`', """
        update(dt,terrain){ PY.field.follow(this,dt,terrain,VS) }
    """)
    source = between(source, 'function Wt(e){', 'At=le.phase===', 'if(Ne.setHour(a)', """
        At=PY.field.hour_after_ending(At??undefined,n,le.phase==='done',j==='title')??null;
        let a=At??9+r*12,o=PY.field.darkness(a),s=.5+o*.5;
    """)
    source = between(source, 'function Wt(e){', 'let e=1/0;for(let t of[...le.actions', '}Se.setEnabled(', """
        const options=le.actions(g.position);
        if(qe==='closed') options.push(...Se.actions(g.position));
        ne=PY.field.choose_action(options,g.position)??null;
    """)
    return between(source, 'function Wt(e){', 'Ht.copy(l.target)', '}else $.setDestination', """
        PY.field.navigate($,l,g,_.forward,d.radius)
    """)
