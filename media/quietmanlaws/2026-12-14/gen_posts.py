import json
D=lambda tpl,font,bg,align='center',posY=0.5,bright=0.45,grain=0.35,overlay=0.25: dict(align=align,bright=bright,font=font,grain=grain,mono=True,overlay=overlay,posY=posY,size=0,tpl=tpl,bg=bg)
posts=[]
def single(id,date,cat,angle,text,caption,q,tags,design):
    posts.append(dict(cat=cat,angle=angle,bg=design['bg'],caption=caption,q=q,tags=tags,design=design,source='ai',status='scheduled',date=date,time='01:00',id=id,text=text))
def carousel(id,date,cat,angle,slides,caption,q,tags,design):
    slides=slides+["*Save* this. Follow @quietmanlaws for more."]
    for i,t in enumerate(slides):
        single(f'{id}-s{i+1:02d}',date,cat,angle,t,caption,q,tags,design)
carousel('qml-1215','2026-12-15','odnosi','Feeling safe',[
 "Small ways to show her she's *safe* with you.",
 "You keep the same tone when you're *angry.*",
 "Her secrets stay *hers,* even around your friends.",
 "You remember the small thing she mentioned last *week.*",
 "You apologize without adding a *but* at the end.",
 "You don't keep score after the fight is *over.*"],
 "Trust is built in moments so small nobody would ever post them. These are the ones she remembers 🤍",
 "Which one matters most to you?",
 ["#relationships","#trust","#relationshipadvice","#emotionalintelligence","#couples","#mensmindset","#quietmanlaws"],
 D('t5','cormorant','kisa'))
single('qml-1216','2026-12-16','psihologija','Needing to be right',
 "If you need to be *right* every time, you've quietly stopped learning.",
 "Being right feels good for a minute. Being curious keeps you growing for years 🧠",
 "When did being wrong teach you the most?",
 ["#psychology","#growthmindset","#selfawareness","#humility","#menspsychology","#mensmindset","#quietmanlaws"],
 D('t1','cormorant','hodnik'))
single('qml-1217','2026-12-17','raskidi','Who you become',
 "The version of you she left is not the version you have to *stay.*",
 "A breakup can feel like a verdict on who you are. It is really a starting point for who you become 🖤",
 "What did you change after your last breakup?",
 ["#breakup","#healing","#movingon","#glowup","#selfrespect","#mensmindset","#quietmanlaws"],
 D('t2','playfair','silueta'))
single('qml-1218','2026-12-18','samopostovanje','Over explaining',
 "Stop explaining yourself to people who already decided to *misunderstand* you.",
 "Some people listen to understand. Others listen for ammunition. Save your words for the first kind 🤐",
 "Who do you keep explaining yourself to?",
 ["#selfrespect","#boundaries","#confidence","#innerpeace","#menspsychology","#mensmindset","#quietmanlaws"],
 D('t1','archivo','hodnik'))
carousel('qml-1219','2026-12-19','disciplina','No excuses',[
 "What a man who stopped making *excuses* does differently.",
 "He trains on the days he's *tired,* just shorter.",
 "He tells himself the truth about where his *money* goes.",
 "He goes to bed when the plan says, not when the scroll *ends.*",
 "He finishes the boring part of the *project.*",
 "He stops waiting for Monday to *fix* Thursday."],
 "Excuses usually sound reasonable. That's exactly what makes them so expensive 🧱",
 "Which excuse costs you the most right now?",
 ["#discipline","#noexcuses","#selfimprovement","#consistency","#mindset","#mensmindset","#quietmanlaws"],
 D('t3','anton','beton'))
single('qml-1220','2026-12-20','dejting','Hot and cold',
 "If she's only warm when you pull away, that isn't *chemistry.* It's a pattern.",
 "Hot and cold can feel like passion. Steady is what actually lets you rest 🧊",
 "Have you ever mistaken a pattern for chemistry?",
 ["#datingadvice","#dating","#relationships","#selfrespect","#attachment","#mensmindset","#quietmanlaws"],
 D('t2','playfair','silueta'))
single('qml-1221','2026-12-21','istine','Comfort zone',
 "Your comfort zone isn't comfortable. It's just *familiar.*",
 "Familiar can feel safe even while it keeps you small. Growth always feels strange at first 🌱",
 "What familiar thing are you ready to leave behind?",
 ["#comfortzone","#growth","#selfimprovement","#mindset","#change","#mensmindset","#quietmanlaws"],
 D('t3','anton','grad'))
json.dump(posts,open('posts.json','w'),indent=1,ensure_ascii=False)
print(len(posts))
