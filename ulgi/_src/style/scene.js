// Бір көрініс, бес қолтаңба. Әр стиль: бояу жинағы + пішінді қалай салатыны.
const K={ // түстер
 flat:{sky:'#FBE9CF',sun:'#F6B653',m1:'#E9C9A6',m2:'#D9A98A',h1:'#7FA08A',h2:'#4F7F73',h3:'#2F5F5B',skin:'#EDB58C',skin2:'#DC9C74',hair:'#2A2330',a:'#D9573B',a2:'#B8432D',b:'#24476B',b2:'#183452',w:'#FFF8EC',gold:'#F0A93A',yurt:'#FFF6E6',felt:'#D9573B',dk:'#2A2330',horse:'#B5683A',mane:'#2A2330',ch:'#E98B6E',flower:'#F6B653',cloud:'#FFF8EC'},
 paper:{sky:'#BFE0E6',sun:'#FFD166',m1:'#F4F7F5',m2:'#8FB9C4',h1:'#A9CF8E',h2:'#79B473',h3:'#4C9A6A',skin:'#F3C49C',skin2:'#E7AD82',hair:'#33272A',a:'#EF6F51',a2:'#D9553A',b:'#2F6DB5',b2:'#23548C',w:'#FFFFFF',gold:'#FFC145',yurt:'#FFFDF7',felt:'#EF6F51',dk:'#33272A',horse:'#C98146',mane:'#3B2A26',ch:'#F0957C',flower:'#FFC145',cloud:'#FFFFFF'},
 water:{sky:'#CFE4EA',sun:'#F7CF7B',m1:'#B7C9D6',m2:'#9DB4C6',h1:'#C6D6A0',h2:'#A4C07C',h3:'#83A866',skin:'#F6CFAE',skin2:'#EDB690',hair:'#4A3A38',a:'#DE7A62',a2:'#C9604B',b:'#5E8DB8',b2:'#46739C',w:'#FFFDF8',gold:'#E9B550',yurt:'#FBF5E8',felt:'#D98068',dk:'#4A3A38',horse:'#C08E60',mane:'#5A4238',ch:'#EE9C85',flower:'#E88A6A',cloud:'#FFFFFF'},
 felt:{sky:'#E9DFC9',sun:'#C8372D',m1:'#2E4A6B',m2:'#1F3350',h1:'#C8372D',h2:'#8E2430',h3:'#1F3350',skin:'#E3B58E',skin2:'#D29F76',hair:'#231F24',a:'#C8372D',a2:'#9E2A2A',b:'#2C6E77',b2:'#1F525A',w:'#F6EEDC',gold:'#E0A536',yurt:'#F6EEDC',felt:'#C8372D',dk:'#231F24',horse:'#8A5232',mane:'#231F24',ch:'#CF7A62',flower:'#E0A536',cloud:'#F6EEDC'},
 ink:{sky:'#FFFFFF',sun:'#FFC83D',m1:'#FFFFFF',m2:'#FFFFFF',h1:'#FFFFFF',h2:'#FFFFFF',h3:'#FFFFFF',skin:'#FFFFFF',skin2:'#FFFFFF',hair:'#1B1B1F',a:'#FFC83D',a2:'#FFC83D',b:'#2F6BFF',b2:'#2F6BFF',w:'#FFFFFF',gold:'#FFC83D',yurt:'#FFFFFF',felt:'#FFC83D',dk:'#1B1B1F',horse:'#FFFFFF',mane:'#1B1B1F',ch:'#FFFFFF',flower:'#FFC83D',cloud:'#FFFFFF'}};
const LINE={water:['#5B4A45',2.6],ink:['#1B1B1F',5]};
let st,c,uid=0;
const col=k=>c[k]||k;
// толтырылған пішін; f – бояу аты; o.n – сызықсыз
function P(d,f,o={}){const l=LINE[st],F=f==='none'?'none':col(f);
 if(st==='felt'&&o.stitch) return `<path d="${d}" fill="${F}"/><path d="${d}" fill="none" stroke="${o.stitch}" stroke-width="2.6" stroke-dasharray="9 7" stroke-linecap="round" clip-path="none" transform="${o.st||''}" opacity=".9"/>`;
 return `<path d="${d}" fill="${F}" ${l&&!o.n?`stroke="${l[0]}" stroke-width="${o.lw||l[1]}" stroke-linejoin="round" stroke-linecap="round"`:''} ${o.x||''}/>`}
// қол-аяқ сияқты жұмыр сызық
function T(d,w,f,o={}){const l=LINE[st],b=`fill="none" stroke-linecap="${o.cap||'round'}" stroke-linejoin="round"`;
 return (l?`<path d="${d}" ${b} stroke="${l[0]}" stroke-width="${w+l[1]*2}"/>`:'')+`<path d="${d}" ${b} stroke="${col(f)}" stroke-width="${w}"/>`}
// жіңішке сызық (бет, қатпар)
const N=(d,w=4,f='dk')=>`<path d="${d}" fill="none" stroke="${col(f)}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`;
const E=(x,y,rx,ry,f,o)=>P(`M${x-rx} ${y}a${rx} ${ry} 0 1 0 ${2*rx} 0a${rx} ${ry} 0 1 0 ${-2*rx} 0Z`,f,o);
const G=(s,t='',cl='part')=>`<g class="${cl}" transform="${t}">${s}</g>`;
// қошқармүйіз
const HORN='M0 0C-4 -26 -34 -34 -44 -14C-50 0 -36 12 -26 4C-20 -2 -26 -10 -32 -7M0 0C4 -26 34 -34 44 -14C50 0 36 12 26 4C20 -2 26 -10 32 -7M0 0V22';
const horn=(x,y,s,f,w=8)=>`<g transform="translate(${x} ${y}) scale(${s})">${N(HORN,w,f)}</g>`;
function face(look,girl,mouth){const d=look*9;const e=st==='ink'?5.5:6.2;
 return `${N(`M${-31+d} -487q9 -7 18 -2`,4.5,'hair')}${N(`M${13+d} -489q9 -5 18 2`,4.5,'hair')}`+
 [-21,22].map(x=>`<ellipse cx="${x+d}" cy="-466" rx="${e}" ry="${e*1.35}" fill="${col('dk')}"/><circle cx="${x+d+2}" cy="-470" r="2" fill="#fff"/>`+(girl?N(`M${x+d-8} -473q8 -8 16 0`,3.4):'')).join('')+
 N(`M${d+look*3} -458q${look*7} 8 ${-look*2} 11`,3.2,st==='ink'||st==='water'?'dk':'skin2')+
 (st==='ink'?'':`<ellipse cx="${-36+d*.6}" cy="-444" rx="12" ry="8" fill="${col('ch')}" opacity=".55"/><ellipse cx="${38+d*.6}" cy="-444" rx="12" ry="8" fill="${col('ch')}" opacity=".55"/>`)+
 (mouth==='open'?`<path d="M${-15+d} -437q16 5 32 -1q-2 22 -16 22q-14 0 -16 -21Z" fill="${st==='ink'?'#1B1B1F':'#8C2F2B'}"/><path d="M${-8+d} -421q9 -7 17 0q-8 7 -17 0Z" fill="${st==='ink'?'#fff':'#E9806F'}"/>`:N(`M${-15+d} -434q16 14 32 -1`,4))}
const HEAD='M-64 -478C-66 -540 66 -540 64 -478C63 -430 34 -402 0 -402C-34 -402 -63 -430 -64 -478Z';
function boy(t){return G(
 G(P('M-50 -232L-47 -22L-9 -22L0 -178L11 -22L49 -22L52 -232Z','b')+N('M0 -178V-205',3,'b2')+
 P('M-58 -4Q-60 -30 -36 -30L-10 -30L-8 -4Z','w')+P('M8 -4L10 -30L34 -30Q62 -30 64 -4Z','w'))+
 G(T('M52 -362C78 -320 84 -280 74 -232',34,'a2')+E(72,-216,16,17,'skin'))+
 G(P('M-60 -384C-70 -320 -64 -260 -58 -212Q0 -200 58 -212C64 -260 70 -320 60 -384Q30 -402 0 -402Q-30 -402 -60 -384Z','a')+
 P('M-63 -318Q0 -306 64 -318L65 -286Q0 -274 -65 -286Z','w',{n:1})+N('M-56 -226Q0 -214 56 -226',3,'a2')+
 P('M-20 -418L20 -418L22 -392Q0 -374 -22 -392Z','skin2',{n:1})+N('M-26 -396Q0 -370 26 -396',9,'a2'))+
 G(E(-64,-462,12,16,'skin')+E(64,-462,12,16,'skin')+P(HEAD,'skin')+face(1,0,'open')+
 P('M-70 -474C-84 -556 -30 -588 12 -574C58 -574 82 -530 69 -474C62 -486 60 -500 54 -512C26 -500 -12 -506 -30 -524C-38 -506 -58 -500 -62 -486Z','hair'))+
 G(T('M-52 -360C-92 -330 -112 -330 -122 -372',34,'a')+T('M-137 -410L-143 -436',11,'skin')+T('M-126 -412L-128 -444',11,'skin')+T('M-115 -412L-113 -442',11,'skin')+T('M-104 -408L-97 -431',11,'skin')+T('M-104 -388L-88 -404',12,'skin')+P('M-143 -404Q-122 -416 -98 -404L-101 -384Q-122 -370 -140 -384Z','skin',{n:1})),t,'fig')}
function girl(t){const br=s=>[0,1,2,3,4,5].map(i=>E(s*(66+i*1.5),-420+i*27,14-i*.9,17,'hair')).join('')+E(s*75,-262,10,9,'a')+P(`M${s*68} -254l${s*16} 0l${s*2} 26l${-s*20} 0Z`,'hair');
 return G(G(P('M-34 -130L-32 -22L-8 -22L-6 -130Z','skin')+P('M6 -130L8 -22L32 -22L34 -130Z','skin')+P('M-34 -78L-32 -22L-8 -22L-7 -78Z','w')+P('M7 -78L8 -22L32 -22L34 -78Z','w')+P('M-46 -4Q-46 -28 -24 -30L-8 -28L-6 -4Z','dk')+P('M6 -4L8 -28L24 -30Q46 -28 46 -4Z','dk'))+
 G(T('M-48 -360C-76 -320 -78 -280 -62 -240',30,'w')+E(-58,-224,15,16,'skin'))+
 G(P('M-54 -384C-60 -330 -56 -300 -52 -280L-88 -124Q0 -98 88 -124L52 -280C56 -300 60 -330 54 -384Q28 -402 0 -402Q-28 -402 -54 -384Z','w')+
 P('M-40 -392L-46 -284L-90 -122Q0 -96 90 -122L46 -284L40 -392L24 -396Q20 -352 0 -340Q-20 -352 -24 -396Z','b')+N('M-46 -284Q0 -272 46 -284',7,'gold')+N('M-86 -144Q0 -118 86 -144',7,'gold')+
 P('M-18 -418L18 -418L20 -392Q0 -376 -20 -392Z','skin2',{n:1})+horn(0,-200,.62,'gold',9))+
 G(br(-1)+br(1))+
 G(P(HEAD,'skin')+face(-1,1,'smile')+
 P('M-66 -462C-78 -540 -40 -568 0 -568C40 -568 78 -540 66 -462C60 -490 44 -516 2 -522C-42 -516 -60 -490 -66 -462Z','hair')+
 P('M-58 -536C-52 -590 52 -590 58 -536Q0 -560 -58 -536Z','a')+N('M-50 -550Q0 -574 50 -550',5,'gold')+horn(0,-566,.26,'gold',14))+
 G(T('M48 -358C76 -330 56 -300 26 -306',30,'w')+E(14,-308,16,15,'skin')),t,'fig')}
function yurt(x,y,s){return G(P('M-150 0L-150 -112Q0 -140 150 -112L150 0Q0 18 -150 0Z','yurt')+P('M-166 -106Q-150 -160 -40 -226Q0 -240 40 -226Q150 -160 166 -106Q0 -146 -166 -106Z','yurt')+
 P('M-42 -224Q0 -254 42 -224Q0 -206 -42 -224Z','felt')+P('M-152 -112Q0 -142 152 -112L152 -84Q0 -114 -152 -84Z','felt',{n:st!=='ink'})+[-108,-54,54,108].map(i=>horn(i,-94-(1-Math.abs(i)/150)*12,.2,'yurt',18)).join('')+
 P('M-34 8L-34 -98Q0 -104 34 -98L34 8Z','b')+N('M0 6V-98',3,'b2')+N('M-20 -50h8M12 -50h8',5,'gold')+
 N('M-110 -122L-34 -224M110 -122L34 -224',5,'gold'),`translate(${x} ${y}) scale(${s})`)}
const cloud=(x,y,s)=>G(P('M-90 20C-124 20 -124 -24 -86 -24C-84 -62 -30 -70 -14 -42C10 -70 60 -56 58 -20C98 -26 104 20 70 20Z','cloud'),`translate(${x} ${y}) scale(${s})`);
function flowers(list){return list.map(([x,y,s])=>G(N('M0 0Q-3 -20 0 -40',4,st==='ink'?'dk':st==='felt'?'w':'h1')+[0,72,144,216,288].map(a=>`<g transform="translate(0 -46) rotate(${a})">${E(0,-10,7,10,'flower')}</g>`).join('')+E(0,-46,5,5,'w',{n:1}),`translate(${x} ${y}) scale(${s})`)).join('')}
function land(sunx=790,suny=265,cl=[[150,150,.8],[1470,300,.8]]){return G(P('M-20 -20H1620V1020H-20Z','sky',{n:1}),'','bg')+
 G(E(sunx,suny,92,92,'sun'))+cl.map(q=>cloud(...q)).join('')+
 G(P('M-20 640L150 420L230 490L400 300L520 440L600 380L780 600L980 390L1080 480L1230 330L1420 530L1500 470L1640 620V800H-20Z','m2')+
 (st==='felt'?'':P('M400 300L520 440L470 420L440 460L400 410L360 450L330 380ZM1230 330L1342 448L1290 436L1250 474L1212 420L1160 452L1140 418ZM980 390L1060 462L1010 450L980 480L930 440Z','w',{n:1})))+
 G(P('M-20 640Q300 540 700 620T1620 590V1020H-20Z','h1')+stitch('M-20 662Q300 562 700 642T1620 612'))}
const stitch=d=>st==='felt'?`<path d="${d}" fill="none" stroke="#F6EEDC" stroke-width="5" stroke-dasharray="18 13" stroke-linecap="round"/>`:'';
const fore=()=>G(P('M-20 800Q420 700 860 780T1620 760V1020H-20Z','h3')+stitch('M-20 822Q420 722 860 802T1620 782'));
function bub(x,y,w,h,f,t,s,tc){return G(P(`M${x-w} ${y}C${x-w} ${y-h*1.25} ${x+w} ${y-h*1.25} ${x+w} ${y}C${x+w} ${y+h*.95} ${x+w*.3} ${y+h} ${x+s*30} ${y+h*.92}L${x+s*74} ${y+h+48}L${x-s*22} ${y+h*.94}C${x-w} ${y+h*.9} ${x-w} ${y+h*.5} ${x-w} ${y}Z`,f)+`<text x="${x}" y="${y+16}" text-anchor="middle" class="t" fill="${tc}">${t}</text>`)}
function talk(){const mid=G(P('M-20 700Q500 600 1000 690T1620 670V1020H-20Z','h2'));
 return land()+yurt(1370,672,1.02)+mid+fore()+
 boy('translate(560 945) scale(1.2)')+girl('translate(1010 945) scale(1.2)')+
 bub(420,165,158,78,'a','Сәлем!',1,st==='ink'?'#1B1B1F':'#fff')+bub(1160,165,186,78,st==='ink'?'w':'b','Қалайсың?',-1,st==='ink'?'#1B1B1F':'#fff')+
 flowers([[180,930,1.2],[290,965,.9],[1290,950,1.2],[1420,915,.9],[785,965,.9]])}
function rider(){ // қырынан: оңға қарайды, координаталар жылқы суретінікі
 return G(T('M910 470C960 520 965 560 940 640',70,'b')+P('M905 650L990 655Q1040 672 1034 694L904 690Z','dk'))+
 G(P('M800 505C790 400 800 290 845 235C880 215 930 215 955 240C985 320 990 420 985 505C1010 560 990 590 960 600C900 610 830 590 800 505Z','a')+N('M955 245C930 330 940 430 975 590',12,'gold')+N('M806 440Q890 470 985 440',18,'b')+horn(868,360,.7,'gold',9))+
 G(P('M868 240L872 200L926 200L930 244Q900 262 868 240Z','skin2',{n:1})+
 P('M845 130C845 80 965 76 968 128C968 140 984 158 986 164C988 172 974 172 972 176C974 206 950 222 918 222C870 222 846 186 845 130Z','skin')+
 `<ellipse cx="944" cy="146" rx="5" ry="7.5" fill="${col('dk')}"/>`+N('M932 126q12 -8 24 -2',5,'hair')+N('M946 192q14 4 22 -4',4.5)+(st==='ink'?'':`<ellipse cx="920" cy="178" rx="12" ry="8" fill="${col('ch')}" opacity=".6"/>`)+
 P('M842 150C836 120 850 104 880 108C888 130 884 150 872 168C876 190 862 204 850 196C844 184 842 170 842 150Z','hair')+
 P('M846 100C850 20 890 -20 908 -48C924 -20 966 24 972 96Z','b')+N('M908 -48V96',4,'gold')+N('M868 60Q908 40 950 58',4,'gold')+
 P('M826 118C816 88 832 74 850 82C864 66 890 68 904 78C924 66 950 70 960 82C986 74 998 96 984 114C930 128 880 128 826 118Z',st==='ink'?'w':'dk'))+
 G(T('M868 285C900 350 960 380 1050 372',50,'a2')+T('M1036 372L1056 371',52,'gold',{cap:'butt'})+E(1078,370,22,20,'skin'))}
function tale(){const H=window.HORSE;const h=G(P(H.all,'mane')+P(H.body,'horse')+
 `<circle cx="1723" cy="321" r="4.5" fill="#fff"/>`,'','part')+
 G(P('M800 470Q905 500 1010 470L1030 660Q905 690 785 655Z','w')+P('M806 640Q905 668 1018 640L1022 660Q905 690 788 655Z','gold',{n:1})+horn(812,585,.55,'felt',12)+horn(1000,585,.55,'felt',12)+P('M800 480C790 440 815 428 835 455Q900 480 975 455C985 425 1012 430 1008 480Q905 515 800 480Z','dk'),'translate(-81 42) scale(1.25 1)');
 const rein=N('M1822 356Q1800 400 1768 424M1792 392Q1672 392 1640 262',8,st==='ink'?'dk':'a2')+N('M1790 394C1640 520 1400 470 1222 392',7,st==='ink'?'dk':'a2')+`<circle cx="1791" cy="393" r="10" fill="${col('gold')}"/>`;
 return land(1010,190,[[430,170,1],[1330,130,.7]])+yurt(265,690,.85)+G(P('M-20 700Q500 620 1000 690T1620 670V1020H-20Z','h2'))+fore()+
 G(h+G(rein)+G(rider(),'translate(142 20)','fig'),'translate(60 150) scale(.68)','fig')+
 [[330,890],[250,920],[415,925]].map(([x,y],i)=>N(`M${x} ${y}q-30 -26 -60 0`,6,st==='flat'||st==='paper'?'h1':st==='felt'?'gold':'dk')).join('')+
 flowers([[110,950,1.1],[640,985,1],[1080,970,1.1],[1500,930,1.2]])}
const DEF={flat:`<filter id="gs" filterUnits="userSpaceOnUse" x="-400" y="-700" width="2600" height="2200"><feGaussianBlur in="SourceAlpha" stdDeviation="16" result="b"/><feOffset in="b" dx="-20" dy="-12" result="o"/><feComposite in="SourceAlpha" in2="o" operator="out" result="i"/><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" seed="4" result="n"/><feColorMatrix in="n" values="0 0 0 0 .16  0 0 0 0 .07  0 0 0 0 .13  0 0 0 -7 4" result="d"/><feComposite in="d" in2="i" operator="in" result="g"/><feComponentTransfer in="g" result="g2"><feFuncA type="linear" slope=".55"/></feComponentTransfer><feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="g2"/></feMerge></filter><filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="4"/><feColorMatrix values="0 0 0 0 .25  0 0 0 0 .12  0 0 0 0 .1  0 0 0 -1.6 1.02"/></filter>
 <linearGradient id="lg" x1="0" y1="0" x2="1" y2="1"><stop offset=".35" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff" stop-opacity="1"/></linearGradient><mask id="mk"><rect width="1600" height="1000" fill="url(#lg)"/></mask>`,
 paper:`<filter id="sh" filterUnits="userSpaceOnUse" x="-400" y="-700" width="2600" height="2200"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="2" seed="3" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="4" result="g"/><feTurbulence type="fractalNoise" baseFrequency=".55" numOctaves="3" seed="8" result="f"/><feDiffuseLighting in="f" surfaceScale=".9" lighting-color="#fff" result="L"><feDistantLight azimuth="235" elevation="62"/></feDiffuseLighting><feComposite in="g" in2="L" operator="arithmetic" k1="1.12" k2="0" k3="0" k4="0" result="t"/><feComposite in="t" in2="g" operator="in" result="p"/>
 <feOffset in="g" dx="-1.5" dy="-1.5" result="e0"/><feComposite in="g" in2="e0" operator="out" result="e1"/><feFlood flood-color="#fff" flood-opacity=".0"/><feComposite in2="e1" operator="in" result="e"/>
 <feGaussianBlur in="g" stdDeviation="9" result="b"/><feOffset in="b" dx="7" dy="12" result="o"/><feColorMatrix in="o" values="0 0 0 0 .1  0 0 0 0 .16  0 0 0 0 .22  0 0 0 .38 0" result="s1"/><feGaussianBlur in="g" stdDeviation="2" result="b2"/><feOffset in="b2" dx="2" dy="4" result="o2"/><feColorMatrix in="o2" values="0 0 0 0 .1  0 0 0 0 .14  0 0 0 0 .2  0 0 0 .34 0" result="s2"/><feMerge><feMergeNode in="s1"/><feMergeNode in="s2"/><feMergeNode in="p"/></feMerge></filter>`,
 water:`<filter id="wc" filterUnits="userSpaceOnUse" x="-400" y="-700" width="2600" height="2200"><feTurbulence type="fractalNoise" baseFrequency=".018" numOctaves="4" seed="7" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="7" result="g"/>
 <feTurbulence type="fractalNoise" baseFrequency=".02 .026" numOctaves="5" seed="21" result="w"/><feColorMatrix in="w" values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  1.5 0 0 0 -.52" result="wash"/><feComposite in="wash" in2="g" operator="in" result="lite"/><feComponentTransfer in="lite" result="lt"><feFuncA type="linear" slope=".26"/></feComponentTransfer>
 <feMorphology in="g" operator="erode" radius="2.4" result="er"/><feGaussianBlur in="er" stdDeviation="3" result="eb"/><feComposite in="g" in2="eb" operator="out" result="ed"/><feColorMatrix in="ed" values=".7 0 0 0 0  0 .7 0 0 0  0 0 .7 0 0  0 0 0 .5 0" result="edge"/><feMerge><feMergeNode in="g"/><feMergeNode in="lt"/><feMergeNode in="edge"/></feMerge></filter>
 <filter id="pp" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".32" numOctaves="4" seed="2" result="f"/><feDiffuseLighting in="f" surfaceScale="1.5" lighting-color="#fff"><feDistantLight azimuth="225" elevation="58"/></feDiffuseLighting></filter>`,
 felt:`<filter id="fl" filterUnits="userSpaceOnUse" x="-400" y="-700" width="2600" height="2200"><feTurbulence type="fractalNoise" baseFrequency=".5" numOctaves="2" seed="5" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="3.5" result="g"/><feTurbulence type="turbulence" baseFrequency=".16 .22" numOctaves="4" seed="9" result="f"/><feDiffuseLighting in="f" surfaceScale="1.7" lighting-color="#fff" result="L"><feDistantLight azimuth="230" elevation="58"/></feDiffuseLighting><feComposite in="g" in2="L" operator="arithmetic" k1="1.14" result="t"/><feComposite in="t" in2="g" operator="in" result="p"/>
 <feMorphology in="g" operator="erode" radius="3" result="er"/><feGaussianBlur in="er" stdDeviation="3.5" result="eb"/><feComposite in="g" in2="eb" operator="out" result="ed"/><feColorMatrix in="ed" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .32 0" result="edge"/><feGaussianBlur in="g" stdDeviation="3" result="b"/><feOffset in="b" dx="2" dy="5" result="o"/><feColorMatrix in="o" values="0 0 0 0 .08  0 0 0 0 .05  0 0 0 0 .05  0 0 0 .5 0" result="s"/><feMerge><feMergeNode in="s"/><feMergeNode in="p"/><feMergeNode in="edge"/></feMerge></filter>`,
 ink:`<filter id="wb" filterUnits="userSpaceOnUse" x="-400" y="-700" width="2600" height="2200"><feTurbulence type="fractalNoise" baseFrequency=".014" numOctaves="2" seed="6" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="7"/></filter>`};
window.draw=(style,scene)=>{st=style;c=K[style];const body=scene==='talk'?talk():tale();
 const css={flat:'.part{filter:url(#gs)}',paper:'.bg,.part{filter:url(#sh)} .fig .fig{filter:none}',water:'.bg,.part{filter:url(#wc)}',felt:'.bg,.part{filter:url(#fl)}',ink:'.part{filter:url(#wb)}'}[style];
 const top={flat:'<g mask="url(#mk)"><rect width="1600" height="1000" filter="url(#grain)" opacity=".35"/></g>',water:'<rect width="1600" height="1000" filter="url(#pp)" style="mix-blend-mode:multiply" opacity=".55"/>'}[style]||'';
 document.body.innerHTML=`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 1000" width="1600" height="1000"><defs>${DEF[style]}</defs><style>${css} .part .part{filter:none} .t{font:800 48px "Inter Display",Inter}</style>${body}${top}</svg>`};

const TY={bg:'#F3EBDD',r:'#C4402F',n:'#16324F',g:'#E3A32E',w:'#FFFDF8'};
function orn(y,h,bg,f,n=10){let o=`<rect x="0" y="${y}" width="1600" height="${h}" fill="${bg}"/>`;for(let i=0;i<n;i++){const x=(i+.5)*1600/n;o+=`<g transform="translate(${x} ${y+h*.56}) scale(${h/92})"><path d="${HORN}" fill="none" stroke="${f}" stroke-width="8" stroke-linecap="round"/></g><path d="M${x+800/n} ${y+h*.28}l${h*.17} ${h*.22}l${-h*.17} ${h*.22}l${-h*.17} ${-h*.22}Z" fill="${f}"/>`}return o}
window.drawType=scene=>{const T='font-family="Inter Display" font-weight="900"';let b;
 if(scene==='talk'){const L=[...'Сәлем!'];const cs=[TY.n,TY.r,TY.n,TY.n,TY.n,TY.g];
  b=`<rect width="1600" height="1000" fill="${TY.bg}"/>${orn(0,120,TY.n,TY.g)}${orn(880,120,TY.n,TY.g)}<text x="800" y="560" text-anchor="middle" ${T} font-size="400" letter-spacing="-12">${L.map((l,i)=>`<tspan fill="${cs[i]}">${l}</tspan>`).join('')}</text><rect x="352" y="650" width="896" height="124" rx="62" fill="${TY.r}"/><text x="800" y="734" text-anchor="middle" font-family="Inter Display" font-weight="700" font-size="68" fill="${TY.w}">Қалайсың?</text>`}
 else{b=`<rect width="1600" height="1000" fill="${TY.r}"/><circle cx="800" cy="350" r="285" fill="${TY.g}"/><g transform="translate(165 20) scale(.56)"><path d="${HORSE.all}" fill="${TY.n}"/></g>${orn(880,120,TY.n,TY.g)}<text x="800" y="815" text-anchor="middle" ${T} font-size="128" fill="${TY.w}" letter-spacing="-3">Керқұла атты Кендебай</text>`}
 document.body.innerHTML=`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 1000" width="1600" height="1000">${b}</svg>`};
