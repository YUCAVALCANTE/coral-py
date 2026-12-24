// Coral.py: os cenários em pixel de cada mundo. Tudo é desenhado por código numa tela pequena (480×90 pixels de console)
// e ampliado sem suavizar no CSS. Cada mundo tem um lugar que conta o assunto dele; o motivo principal fica no meio (x≈240).
window.CoralCenarios=(()=>{
const W=480,H=90,CHAO=76;
const hex=c=>[1,3,5].map(i=>parseInt(c.slice(i,i+2),16));
const mix=(a,b,t)=>{const A=hex(a),B=hex(b);return '#'+A.map((v,i)=>Math.round(v+(B[i]-v)*t).toString(16).padStart(2,'0')).join('')};
const cla=(c,t=.25)=>mix(c,'#ffffff',t),esc=(c,t=.3)=>mix(c,'#07040f',t);
const NOITE='#140c28',CREME='#fff1c9',AMA='#ffd43b',LUZ='#ffe27a',PRETO='#0d0819';
let g,rnd;
const semear=n=>{let s=n*7919+7;rnd=()=>(s=s*16807%2147483647)/2147483647};
const R=(x,y,w,h,c)=>{g.fillStyle=c;g.fillRect(Math.round(x),Math.round(y),Math.round(w),Math.round(h))};
// caixa com luz em cima e à esquerda e sombra embaixo e à direita, como os blocos do jogo
const caixa=(x,y,w,h,c)=>{R(x,y,w,h,PRETO);R(x+1,y+1,w-2,h-2,c);R(x+1,y+1,w-2,1,cla(c,.4));R(x+1,y+1,1,h-2,cla(c,.4));R(x+1,y+h-2,w-2,1,esc(c));R(x+w-2,y+1,1,h-2,esc(c))};
const disco=(cx,cy,r,c)=>{for(let y=-r;y<=r;y++){const m=Math.round(Math.sqrt(r*r+r*.8-y*y))||0;if(r*r+r*.8-y*y>0)R(cx-m,cy+y,m*2+1,1,c)}};
const tri=(cx,y,h,c,k=1,luz)=>{for(let i=0;i<h;i++){const m=Math.floor(i*k);R(cx-m,y+i,m*2+1,1,c);if(luz)R(cx,y+i,m+1,1,luz)}};
const des=(x,y,rows,pal)=>rows.forEach((l,j)=>[...l].forEach((ch,i)=>{if(pal[ch])R(x+i,y+j,1,1,pal[ch])}));
const L35={'0':'755557','1':'262227','2':'717747','3':'717117',a:'006357',b:'446556',x:'005225',y:'055216','>':'421024','_':'000007','=':'070070','?':'617202','.':'000002','"':'550000','f':'324222','(':'244442',')':'211112','T':'722222','n':'006555','{':'326223','}':'623226',':':'020020','s':'034216','p':'065644','r':'056444','i':'202222','t':'272223','!':'222202','d':'113553','5':'747117','4':'557111','6':'747557','8':'757557','9':'757117','<':'124210','@':'757747'};
const letra=(x,y,ch,c)=>{const m=L35[ch];if(!m)return;const r=m.length===6?m:m+'0';[...r].forEach((d,j)=>{for(let b=0;b<3;b++)if(+d>>(2-b)&1)R(x+b,y+j,1,1,c)})};
const texto=(x,y,s,c)=>[...s].forEach((ch,i)=>letra(x+i*4,y,ch,c));
function ceu(cor,estrelas=60){const n=9;for(let i=0;i<n;i++)R(0,i*CHAO/n,W,CHAO/n+1,mix(NOITE,cor,(i/(n-1))**1.5));
  for(let i=0;i<estrelas;i++){const x=rnd()*W,y=rnd()*46;R(x,y,1,1,rnd()>.75?AMA:'#e9e1ff');if(rnd()>.93){R(x-1,y,3,1,'#e9e1ff');R(x,y-1,1,3,'#e9e1ff')}}}
const lua=(x,y,r=6,c='#ffe27a')=>{disco(x,y,r,c);disco(x-2,y-2,1,cla(c,.5));R(x+2,y+1,2,2,esc(c,.12))};
const nuvem=(x,y,c)=>{R(x+4,y,10,2,c);R(x+1,y+2,18,2,c);R(x,y+4,24,2,c)};
const morros=(base,a,f,c,o=0)=>{for(let x=0;x<W;x+=4){const h=Math.round(base+a*Math.sin(x/f+o)+a*.5*Math.sin(x/(f*.37)+o*2));R(x,CHAO-h,4,h,c);R(x,CHAO-h,4,1,cla(c,.18))}};
const chao=(c,c2)=>{R(0,CHAO,W,H-CHAO,c);R(0,CHAO,W,2,c2);for(let x=0;x<W;x+=8)if(rnd()>.4)R(x,CHAO+2,4,1,c2);for(let i=0;i<70;i++)R(rnd()*W,CHAO+4+rnd()*9,2,1,rnd()>.5?esc(c,.35):cla(c,.12))};
const arvore=(x,k,c,t='#5b3a29')=>{const y=CHAO;R(x-1,y-5*k,3,5*k,t);disco(x,y-7*k,3*k,esc(c,.25));disco(x-1,y-8*k,2*k+1,c);R(x-k-1,y-9*k,k,1,cla(c,.35))};
const pinheiro=(x,h,c)=>{R(x-1,CHAO-4,2,4,'#4a2f22');for(let i=0;i<3;i++)tri(x,CHAO-4-h+i*h/4,h/2,i%2?cla(c,.08):c,.62,esc(c,.25))};
const moita=(x,c)=>{disco(x,CHAO-2,3,esc(c,.2));disco(x+4,CHAO-1,2,c);R(x-2,CHAO-4,2,1,cla(c,.3))};
const casa=(x,w,h,c,telha,luz=LUZ)=>{const y=CHAO-h;caixa(x,y,w,h,c);for(let i=0;i<5;i++)R(x-2+i,y-i,w+4-2*i,1,i===0?esc(telha):telha);R(x+Math.floor(w/2)-2,CHAO-7,5,7,PRETO);R(x+Math.floor(w/2)-1,CHAO-6,3,6,esc(c,.5));R(x+3,y+4,3,3,luz);R(x+w-6,y+4,3,3,luz)};
// samambaia: folhas em arco com pinas dos dois lados; palmeira-juçara: tronco fino e folhas caídas
const sam=(x,h,cor)=>[-1,1,-.55,.55,0].forEach((d,i)=>{const q=i%2?cor:esc(cor,.18);for(let t=0;t<=1;t+=1/h){const a=x+d*h*1.05*t,b=CHAO+1-h*(1.5*t-.95*t*t*Math.abs(d)-.25*t*t);R(a,b,1,1,cla(q,.15));const m=Math.round(3*(1-t)+.4);R(a-m,b+1,m,1,q);R(a+1,b+1,m,1,q)}});
const jucara=(x,h,cor)=>{for(let y=0;y<h;y++)R(x+Math.round(Math.sin(y/h*2)*1.5),CHAO-y,2,1,y%5?'#8a7a68':'#6a5a4e');const a=x+2,b=CHAO-h;R(a-1,b,3,4,'#6f9a4a');[[-1,1],[1,1],[-.8,.25],[.8,.25],[-.35,-.35],[.4,-.3]].forEach(([d,q],i)=>{for(let k=0;k<=12;k++){const X=a+d*k,Y=b-Math.sin(k/12*2.2)*5+q*k*.55;R(X,Y,1,1,cla(cor,.2));R(X,Y+1,1,k<2?1:3-(k>9),i%2?cor:esc(cor,.2))}})};
const placa=(x,y,w,h,c=CREME)=>{R(x+w/2-1,y+h,2,CHAO-y-h,'#7a4e33');caixa(x,y,w,h,c)};
const PANDA=['..KK....KK..','.KKWWWWWWKK.','..WWWWWWWW..','.WWKKWWKKWW.','.WWKLWWLKWW.','.WWWWKKWWWW.','..WWWWWWWW..','.KKKWWWWKKK.','KKKWWWWWWKKK','KKKWWWWWWKKK','.KKWWWWWWKK.','..KKKWWKKK..','..KKKWWKKK..'];
const URSO=['....................WW..','..................WWWWW.','....WWWWWWWWWWWW.WWWKWWK','..WWWWWWWWWWWWWWWWWWWWWs','.WWWWWWWWWWWWWWWWWWWWW..','.WWWWWWWWWWWWWWWWWWs....','.WWWWWWWWWWWWWWWWWs.....','.sWWWWWWWWWWWWWWWs......','.sWWWsssssssssWWWs......','.sWWs.WWs..WWs.WWs......','.WWW..WWW..WWW.WWW......'];
const INSETO=['.k..k.','..kk..','kBBBBk','.BLBB.','kBBBBk','.BBBB.','k....k'];
// [cor do horizonte, chão, grama, desenho]
const MUNDOS=[
['#2f5f9e','#17402f','#2f8a4c',()=>{lua(184,21);morros(26,7,26,'#26386e');morros(12,5,17,'#1d4f49',2);chao('#17402f','#2f8a4c');
  [[34,30],[52,22],[150,34],[164,24],[338,32],[356,24],[446,30]].forEach(([x,h])=>jucara(x,h,'#2f8a4c'));[[14,12],[92,11],[206,10],[318,11],[404,13]].forEach(([x,h])=>sam(x,h,'#3a9a55'));[70,120,190,330,425].forEach(x=>moita(x,'#3f9a58'));casa(108,24,15,'#8a5a44','#c2410c');casa(368,22,14,'#6a5a9e','#3776ab');
  // o computador antigo da primeira linha de código, com o ovo de onde sai a cobra
  caixa(226,42,42,28,'#c9bfa8');caixa(230,45,34,20,'#0b2a1c');texto(233,49,'>print',"#5ee06a");texto(233,56,'"!"_','#5ee06a');R(232,70,30,2,PRETO);caixa(222,71,50,6,'#a99f88');for(let i=0;i<10;i++)R(226+i*4,73,2,1,PRETO);R(262,67,3,1,'#ff4d6d');
  disco(292,CHAO-5,4,CREME);R(289,CHAO-10,7,2,CREME);R(290,CHAO-11,5,1,CREME);R(291,CHAO-12,3,1,CREME);R(290,CHAO-10,1,3,'#fffbe8');R(290,CHAO-7,2,2,'#e8322b');R(294,CHAO-4,2,2,'#e8322b');R(288,CHAO-1,10,1,'#7a4e33')}],
['#8a5a1f','#3d2a14','#8a6420',()=>{lua(110,16);morros(20,6,30,'#4a2f3a');chao('#3d2a14','#8a6420');
  // a feira: cada barraca vende um tipo de valor
  [[60,'#e8322b','"a"'],[126,'#4aa3ff','10'],[196,'#4aa3ff','10'],[250,'#5ee06a','1.5'],[304,'#ff7ab0','"a"'],[358,'#ffd43b','T?'],[420,'#5ee06a','1.5']].forEach(([x,c,s])=>{R(x,CHAO-26,2,26,'#7a4e33');R(x+38,CHAO-26,2,26,'#7a4e33');for(let i=0;i<10;i++){R(x-2+i*4.4,CHAO-34,5,8,i%2?CREME:c);R(x-2+i*4.4,CHAO-26,4,2,i%2?CREME:c)}caixa(x+2,CHAO-12,36,12,'#a8703f');R(x+4,CHAO-24,32,1,'#fff1c955');caixa(x+20-s.length*2-2,CHAO-11,s.length*4+4,9,PRETO);texto(x+20-s.length*2+.5,CHAO-9,s,c);[8,16,24,31].forEach(k=>{disco(x+k,CHAO-14,2,c);R(x+k-1,CHAO-15,1,1,'#ffffff')})});
  for(let x=0;x<W;x+=12){const y=30+Math.round(3*Math.sin(x/19));R(x,y,12,1,'#5b3a29');R(x+4,y+1,2,3,x%24?LUZ:'#ff9e64')}}],
['#14756f','#123a3b','#1f7f72',()=>{lua(172,13);morros(24,8,28,'#17455a');chao('#123a3b','#1f7f72');
  // o depósito: cada caixa tem um nome e guarda um valor
  caixa(186,34,112,42,'#5b3a29');for(let i=0;i<14;i++)R(180+i*2,33-i,124-i*4,1,i%3?'#8a3f2a':'#b3552f');for(let x=190;x<296;x+=8)R(x,36,1,38,'#432a1e');caixa(214,48,58,28,PRETO);
  [[220,60,'x'],[236,60,'y'],[252,60,'a'],[228,46,'b'],[244,46,'n']].forEach(([x,y,s],i)=>{caixa(x,y+(y<50?1:0),15,15,['#d9a05b','#4aa3ff','#ff7ab0','#5ee06a','#ffd43b'][i]);R(x+4,y+4,7,8,CREME);letra(x+6,y+5,s,PRETO)});
  [[36,'x'],[60,'y'],[140,'a'],[320,'b'],[338,'n'],[410,'x'],[430,'s']].forEach(([x,s],i)=>{caixa(x,CHAO-16,16,16,i%2?'#c58a4a':'#d9a05b');R(x+4,CHAO-12,8,8,CREME);letra(x+6,CHAO-11,s,PRETO)});arvore(100,3,'#1f8a78');arvore(380,3,'#1f8a78');arvore(462,2,'#1f8a78')}],
['#a33a1c','#3a1f1c','#8a4a24',()=>{lua(120,20,8,'#ff9e64');morros(30,9,24,'#5a2433');morros(14,5,15,'#4a2222',1);chao('#3a1f1c','#8a4a24');
  // a encruzilhada: a placa do if e a do else
  for(let i=0;i<14;i++){const k=i*3;R(240-3-i*.4-k,CHAO+i,6+i,1,'#d9a05b');R(240-3+k-i*.4,CHAO+i,6+i,1,'#d9a05b')}
  R(239,34,4,42,'#7a4e33');R(242,34,1,42,'#4a2f22');caixa(206,36,32,12,'#5ee06a');tri(203,37,1,'#5ee06a');for(let i=0;i<5;i++)R(205-i,38+i,1,9-2*i>0?9-2*i:1,'#5ee06a');texto(213,39,'if a','#0d0819');
  caixa(244,51,34,12,'#ff4d6d');for(let i=0;i<5;i++)R(278+i,53+i,1,9-2*i>0?9-2*i:1,'#ff4d6d');texto(252,54,'!a ?','#0d0819');
  [30,74,150,330,392,440].forEach((x,i)=>{const h=14+i%3*4;R(x,CHAO-h,5,h,'#3f8a4c');R(x+1,CHAO-h,1,h,'#6fbf6a');R(x-5,CHAO-h+6,5,3,'#3f8a4c');R(x-5,CHAO-h+2,3,5,'#3f8a4c');R(x+5,CHAO-h+9,5,3,'#3f8a4c');R(x+8,CHAO-h+4,3,6,'#3f8a4c')})}],
['#5a3fae','#241a4a','#5b46a8',()=>{lua(90,16);morros(28,8,33,'#32266e');chao('#241a4a','#5b46a8');[24,70,120,372,420,460].forEach((x,i)=>pinheiro(x,18+i%3*5,'#3b3a8a'));
  // o trem: cada vagão tem um índice, a contar do zero
  R(0,CHAO-2,W,1,'#b8acd9');for(let x=0;x<W;x+=6)R(x,CHAO-1,3,2,'#7a4e33');
  caixa(300,CHAO-24,20,20,'#e8322b');R(303,CHAO-20,8,7,LUZ);caixa(319,CHAO-16,20,12,'#e8322b');R(330,CHAO-24,5,8,PRETO);R(329,CHAO-26,7,2,'#4a4058');R(339,CHAO-7,4,3,AMA);nuvem(334,34,'#cfc4ee');nuvem(352,24,'#8f82bd');[304,313,324,333].forEach(x=>{disco(x,CHAO-4,2,PRETO);R(x,CHAO-4,1,1,CREME)});
  ['0','1','2','3'].forEach((n,i)=>{const x=272-i*28,c=['#ffd43b','#4aa3ff','#5ee06a','#ff7ab0'][i];caixa(x,CHAO-20,25,16,c);caixa(x+8,CHAO-17,9,10,PRETO);letra(x+11,CHAO-15,n,CREME);R(x+25,CHAO-8,3,2,'#b8acd9');[5,19].forEach(k=>{disco(x+k,CHAO-4,2,PRETO);R(x+k,CHAO-4,1,1,CREME)})})}],
['#246e4a','#1a3326','#3a8a52',()=>{lua(176,10);chao('#1a3326','#3a8a52');
  // a biblioteca das chaves: cada livro só abre com a palavra certa
  caixa(150,22,180,54,'#4a2f22');[24,41,58].forEach((y,l)=>{R(153,y+15,174,2,'#8a5a3a');let x=155;while(x<322){const w=3+Math.floor(rnd()*4),h=9+Math.floor(rnd()*5);if(Math.abs(x-240)<22&&l>0){x+=w+1;continue}const c=['#e8322b','#4aa3ff','#ffd43b','#5ee06a','#c58ae0','#ff9e64'][Math.floor(rnd()*6)];R(x,y+15-h,w,h,c);R(x,y+15-h,1,h,cla(c,.4));R(x+1,y+18-h,w-1,1,esc(c));x+=w+1}});
  caixa(219,42,43,34,'#7a4e33');caixa(223,46,17,30,'#5b3a29');caixa(241,46,17,30,'#5b3a29');disco(240,57,5,AMA);R(239,56,3,3,PRETO);R(240,58,1,4,PRETO);
  [[96,'a'],[352,'x']].forEach(([x,s])=>{placa(x,CHAO-26,22,12);disco(x+6,CHAO-20,2,'#c2410c');R(x+8,CHAO-20,5,1,'#c2410c');R(x+11,CHAO-19,1,2,'#c2410c');letra(x+16,CHAO-23,s,PRETO)});[30,64,410,450].forEach((x,i)=>arvore(x,3+i%2,'#3a8a52'));[130,395].forEach(x=>{R(x,CHAO-20,1,20,CREME);disco(x,CHAO-22,2,LUZ)})}],
['#8a2a5c','#331833','#8a3a6a',()=>{lua(100,17);morros(18,5,22,'#4a1f4a');chao('#331833','#8a3a6a');
  // a fábrica: entra um valor, a máquina trabalha, sai outro
  caixa(196,36,92,40,'#8a4a6a');for(let i=0;i<4;i++){for(let k=0;k<10;k++)R(198+i*22,36-k,22-k*2,1,k%4?'#c2528a':'#e07ab0')}[[204,20],[268,16]].forEach(([x,y])=>{caixa(x,y,9,CHAO-40-y+4,'#6a5a7e');R(x,y+3,9,2,'#e8322b')});nuvem(208,10,'#b8a0c4');nuvem(272,6,'#b8a0c4');
  caixa(222,48,40,20,PRETO);texto(226,54,'f(x)',AMA);R(226,63,30,2,'#5ee06a');[200,212,266,276].forEach(x=>R(x,46,6,6,LUZ));
  R(60,CHAO-8,136,3,'#4a4058');R(288,CHAO-8,140,3,'#4a4058');for(let x=60;x<428;x+=10)if(x<196||x>286){disco(x+3,CHAO-3,2,'#8a7bb8');R(x,CHAO-8,4,1,'#8a7bb8')}
  [74,106,138,170].forEach((x,i)=>{caixa(x,CHAO-19,11,11,'#4aa3ff');letra(x+4,CHAO-17,'x',CREME)});[300,332,364,396].forEach(x=>{caixa(x,CHAO-19,11,11,'#5ee06a');letra(x+4,CHAO-17,'y',PRETO)})}],
['#3a49b8','#1a2040','#3f4fae',()=>{lua(178,16,7,'#cfd6ff');morros(30,10,35,'#262a6a');chao('#1a2040','#3f4fae');
  // a torre em construção pela planta (classe) e os bugs que aparecem no caminho
  caixa(222,30,40,46,'#7a86d8');for(let y=34;y<74;y+=6)for(let x=224+(y/6%2)*4;x<258;x+=8)R(x,y,6,1,'#5561b8');for(let i=0;i<5;i++)caixa(220+i*9,24,7,8,'#7a86d8');caixa(235,56,14,20,PRETO);R(228,40,6,8,LUZ);R(250,40,6,8,PRETO);
  R(268,22,2,54,'#ffd43b');R(276,22,2,54,'#ffd43b');for(let y=24;y<76;y+=8){R(268,y,10,1,'#ffd43b');R(270+(y%16?0:3),y+3,3,3,'#c2410c')}R(240,18,38,2,'#ffd43b');R(246,20,1,8,CREME);
  caixa(150,CHAO-34,48,30,'#2d62c0');for(let i=1;i<6;i++){R(150+i*8,CHAO-33,1,28,'#4a80dc');if(i<4)R(151,CHAO-34+i*7,46,1,'#4a80dc')}R(162,CHAO-26,24,1,CREME);R(162,CHAO-26,1,18,CREME);R(185,CHAO-26,1,18,CREME);R(162,CHAO-9,24,1,CREME);R(170,CHAO-15,7,1,CREME);R(170,CHAO-15,1,6,CREME);R(176,CHAO-15,1,6,CREME);R(152,CHAO-4,2,4,'#7a4e33');R(194,CHAO-4,2,4,'#7a4e33');
  [[60,60],[110,50],[300,62],[330,48],[380,60],[440,54]].forEach(([x,y],i)=>des(x,y+(i%2)*4,INSETO,{k:'#c9c0ff',B:i%2?'#ff4d6d':'#5ee06a',L:'#ffffff'}));[24,350,420].forEach(x=>pinheiro(x,20,'#2f3a8a'))}],
['#9a5a2a','#14304a','#2f6a9a',()=>{lua(100,16);morros(12,4,28,'#4a2f4a');R(0,CHAO-4,W,H,'#16405f');for(let i=0;i<70;i++)R(rnd()*W,CHAO-2+rnd()*15,5,1,rnd()>.5?'#3f86b8':'#1f5a80');
  // o porto: cada contêiner traz um pacote pronto
  caixa(150,CHAO-6,190,10,'#6a5a5e');for(let x=154;x<338;x+=12)R(x,CHAO+3,4,8,'#3a2f38');
  const cs=['#e8322b','#4aa3ff','#5ee06a','#ffd43b','#c58ae0','#ff9e64'];let k=0;[[196,0],[224,0],[252,0],[210,1],[238,1],[224,2]].forEach(([x,l])=>{const y=CHAO-18-l*12,c=cs[k++];caixa(x,y,27,12,c);for(let i=3;i<24;i+=4)R(x+i,y+2,1,8,esc(c,.25))});
  R(296,16,4,CHAO-22,'#ffd43b');R(306,16,3,CHAO-22,'#d9a020');for(let y=20;y<66;y+=8)R(296,y,12,1,'#d9a020');R(232,14,96,3,'#ffd43b');for(let x=236;x<326;x+=7)R(x,17,3,1,'#d9a020');R(300,8,2,6,'#ffd43b');R(250,17,1,12,CREME);R(312,17,14,6,'#8a5a1f');caixa(240,29,22,8,'#4aa3ff');
  [[60,'#e8322b'],[392,'#5ee06a']].forEach(([x,c])=>{for(let i=0;i<8;i++)R(x-28+i,CHAO-6+i,60-i*2,1,i<2?CREME:c);caixa(x+8,CHAO-20,14,14,CREME);R(x+11,CHAO-17,3,3,'#4aa3ff');R(x+17,CHAO-17,3,3,'#4aa3ff');caixa(x-20,CHAO-13,12,8,'#ffd43b');caixa(x-7,CHAO-13,12,8,'#c58ae0')})}],
['#7a5a4a','#4a3524','#a8845a',()=>{lua(180,16,7);morros(10,4,40,'#5a4444');chao('#4a3524','#a8845a');
  // as pirâmides são grades de blocos: a mesma ideia do array
  const pir=(cx,n,b,c)=>{for(let l=0;l<n;l++){const q=n-l;for(let i=0;i<q;i++){const x=cx-q*b/2+i*b,y=CHAO-(l+1)*b;R(x,y,b,b,i<q/2?c:esc(c,.22));R(x,y,b,1,cla(c,.35));R(x+b-1,y,1,b,esc(c,.4))}}};
  pir(96,5,6,'#8a6a4a');pir(410,6,6,'#8a6a4a');pir(330,4,6,'#a07c54');pir(240,8,7,'#d9b06a');
  ['1','2','3'].forEach((n,i)=>letra(228+i*8,CHAO-5,n,'#4a2f14'));
  [160,186,300,450,40].forEach(x=>{R(x,CHAO-14,2,14,'#7a4e33');[[-6,-15],[-4,-18],[1,-18],[3,-15]].forEach(([a,b])=>R(x+a,CHAO+b,6,2,'#3f8a4c'))});for(let x=0;x<W;x+=31)R(x,CHAO+7,14,1,'#c49a68')}],
['#2a6a5a','#14302a','#3a7a4a',()=>{lua(300,14,7);chao('#14302a','#3a7a4a');
  for(let i=0;i<62;i++){const x=rnd()*W;if(x>208&&x<282)continue;const c=['#2f6a4a','#3f8a55','#58a868'][i%3],h=40+rnd()*36;R(x,CHAO-h,3,h,c);R(x,CHAO-h,1,h,cla(c,.25));for(let y=CHAO-h;y<CHAO;y+=9)R(x-.5,y,4,1,esc(c,.35));R(x+3,CHAO-h+7,6,2,c);R(x-6,CHAO-h+13,6,2,c)}
  des(234,CHAO-13,PANDA,{K:'#1f1a26',W:'#f6f0ff',L:'#ffffff'});des(214,CHAO-13,PANDA,{K:'#1f1a26',W:'#f6f0ff',L:'#ffffff'});R(247,CHAO-12,1,10,'#58a868');R(248,CHAO-11,3,1,'#8ff07a');
  // a tabela na placa
  placa(256,CHAO-34,30,22);for(let i=0;i<4;i++)R(259,CHAO-31+i*5,24,1,'#8a7bb8');[259,267,275,282].forEach(x=>R(x,CHAO-31,1,16,'#8a7bb8'));R(260,CHAO-30,22,4,'#4aa3ff')}],
['#176a86','#12303c','#2a8096',()=>{lua(120,16);chao('#12303c','#2a8096');
  // as montanhas são um gráfico: a linha liga os picos, as barras são os prédios
  const p=[[0,20],[40,34],[84,24],[130,42],[176,30],[214,52],[256,38],[300,60],[342,44],[386,54],[430,32],[480,40]];
  for(let i=0;i<p.length-1;i++){const [a,b]=p[i],[c,d]=p[i+1];for(let x=a;x<c;x+=2){const h=Math.round(b+(d-b)*(x-a)/(c-a));R(x,CHAO-h,2,h,'#1c5468');R(x,CHAO-h+4,2,3,'#246a80')}}
  for(let i=0;i<p.length-1;i++){const [a,b]=p[i],[c,d]=p[i+1];for(let x=a;x<c;x++)R(x,CHAO-Math.round(b+(d-b)*(x-a)/(c-a))-1,2,2,'#ff9e64')}p.forEach(([x,h])=>{R(x-2,CHAO-h-3,5,5,PRETO);R(x-1,CHAO-h-2,3,3,AMA)});
  [[206,14,'#4aa3ff'],[222,22,'#5ee06a'],[238,18,'#ffd43b'],[254,30,'#ff4d6d'],[270,25,'#c58ae0']].forEach(([x,h,c])=>{caixa(x,CHAO-h,13,h,c);for(let y=CHAO-h+4;y<CHAO-3;y+=5){R(x+3,y,2,2,LUZ);R(x+8,y,2,2,LUZ)}});R(200,CHAO-36,1,36,CREME);R(200,CHAO-1,90,1,CREME);[60,110,330,410,450].forEach((x,i)=>pinheiro(x,12+i%2*4,'#1f7a6a'))}],
['#b04a34','#14344a','#e0b070',()=>{disco(240,54,20,'#ffb45a');disco(240,54,16,'#ffd07a');R(0,CHAO-18,W,18,'#1c5a78');for(let i=0;i<80;i++)R(rnd()*W,CHAO-17+rnd()*17,6,1,rnd()>.5?'#4a94b0':'#2a7090');for(let i=0;i<8;i++)R(240-16+i*1.5,CHAO-16+i*2,32-i*3,1,'#ffd07a');
  // as ondas têm a forma de uma distribuição
  const sino=(c,m,s,a,cl)=>{for(let x=c-60;x<c+60;x+=2){const h=Math.round(a*Math.exp(-((x-m)**2)/(2*s*s)));if(h>0){R(x,CHAO-2-h,2,h,cl);R(x,CHAO-2-h,2,1,'#e6f7ff')}}};sino(210,206,15,24,'#2f86a8');sino(276,280,18,17,'#3f9ab8');sino(96,96,20,14,'#2f86a8');sino(396,396,17,18,'#2f86a8');
  R(0,CHAO-2,W,H,'#b08450');R(0,CHAO-2,W,2,'#e0b070');for(let i=0;i<80;i++)R(rnd()*W,CHAO+2+rnd()*11,2,1,rnd()>.5?'#8a6238':'#d9a868');
  [[150,24],[328,28],[40,26],[446,22]].forEach(([x,h],i)=>{const s=i%2?-1:1;for(let y=0;y<h;y++)R(x+s*Math.round((y/h)**2*6),CHAO-y,3,1,y%4?'#7a4e33':'#a06a44');const a=x+s*6,b=CHAO-h;[[-11,2],[-9,-2],[-3,-5],[3,-3],[6,2]].forEach(([p,q])=>{R(a+p,b+q,9,2,'#2f8a4c');R(a+p+1,b+q,6,1,'#5ec06a')});R(a,b+2,2,2,'#5b3a29')});
  R(290,CHAO+3,5,1,'#ff7ab0');R(291,CHAO+2,3,3,'#ff7ab0')}],
['#1f5a7a','#c4d8ea','#f2f8ff',()=>{for(let k=0;k<3;k++)for(let x=0;x<W;x+=2){const y=16+k*8+Math.round(5*Math.sin(x/31+k)+3*Math.sin(x/11));R(x,y,2,7+k,['#2f9a7a','#3fc08a','#5ad0b0'][k]+'66')}lua(110,14,5,'#e9f4ff');
  [[60,30],[130,44],[330,40],[420,34]].forEach(([x,h])=>{tri(x,CHAO-h,h,'#7fa8c8',.8,'#5a86aa');tri(x,CHAO-h,9,'#ffffff',.8,'#d6e8f6')});R(0,CHAO,W,H,'#a9c4dc');R(0,CHAO,W,3,'#f2f8ff');for(let i=0;i<60;i++)R(rnd()*W,CHAO+4+rnd()*9,5,1,rnd()>.5?'#c9def0':'#8fb0cc');
  des(228,CHAO-11,URSO,{W:'#ffffff',K:'#1f1a26',s:'#b8cfe2'});des(258,CHAO-7,['..WW..','.WWWWW','WWWWKW','WWWWWK','W.WW.W'],{W:'#ffffff',K:'#1f1a26'});
  // iglu e colunas de gelo: os dados em colunas
  disco(300,CHAO-3,13,'#d6e8f6');R(284,CHAO,34,4,'#f2f8ff');for(let y=CHAO-13;y<CHAO;y+=4)R(289,y,23,1,'#9ab8d2');R(296,CHAO-7,8,7,'#1f3a5a');[[184,22],[194,30],[204,17]].forEach(([x,h])=>{caixa(x,CHAO-h,9,h,'#8fd0ee');for(let y=CHAO-h+4;y<CHAO-2;y+=4)R(x+2,y,5,1,'#d6f2ff')});for(let i=0;i<40;i++)R(rnd()*W,rnd()*70,1,1,'#ffffff')}],
['#7a2a86','#2a1838','#6a3a86',()=>{morros(22,7,30,'#3f2052');chao('#2a1838','#6a3a86');
  // a lua em todas as fases e o relógio da torre: o tempo passa e se repete
  [0,1,2,3,4,5,6].forEach(i=>{const x=150+i*30,y=15-Math.round(6*Math.sin(i/6*Math.PI)),d=[7,5,3,0,-3,-5,-7][i];disco(x,y+4,5,'#ffe27a');if(d)for(let k=0;k<3;k++)disco(x+d+(d>0?k:-k),y+4,5,'#1f1236')});
  caixa(224,34,32,42,'#8a6a9e');for(let i=0;i<9;i++)R(222+i*2,33-i,36-i*4,1,'#c2410c');R(240,20,1,5,CREME);disco(240,45,8,PRETO);disco(240,45,7,CREME);R(240,40,1,6,PRETO);R(240,45,5,1,PRETO);[[240,39],[246,45],[240,51],[234,45]].forEach(([x,y])=>R(x,y,1,1,'#c2410c'));caixa(234,62,13,14,PRETO);R(228,58,4,5,LUZ);R(249,58,4,5,LUZ);
  casa(168,26,16,'#6a5a9e','#a21caf');casa(280,28,18,'#5a4a8e','#e07ab0');casa(60,24,14,'#6a5a9e','#c2410c');casa(392,26,17,'#5a4a8e','#a21caf');[['#ff9ecb',130],['#5ec06a',318],['#ff9e64',350],['#e9f4ff',110],['#ff9e64',26],['#5ec06a',440]].forEach(([c,x])=>arvore(x,3,c))}],
['#3f6a2a','#1c331c','#4f8a2f',()=>{lua(120,16);morros(18,6,26,'#234a33');chao('#1c331c','#4f8a2f');
  // a árvore de decisão: cada galho é uma pergunta, cada folha uma resposta
  for(let i=0;i<22;i++)R(237-(i>16?i-16:0),CHAO-22+i,7+(i>16?(i-16)*2:0),1,'#7a4e33');R(238,CHAO-22,2,22,'#a06a44');
  const g2=(x1,y1,x2,y2)=>{const n=Math.max(Math.abs(x2-x1),Math.abs(y2-y1));for(let i=0;i<=n;i++)R(x1+(x2-x1)*i/n,y1+(y2-y1)*i/n,3,3,'#7a4e33')};
  [[240,38],[212,46],[268,46],[196,32],[284,32],[224,26],[256,26],[240,18]].forEach(([x,y],i)=>disco(x,y,i<1?18:12,i%2?'#2f6a2a':'#275a28'));[[230,14],[206,28],[270,26],[250,40]].forEach(([x,y])=>disco(x,y,5,'#4f8a2f'));
  g2(239,54,239,46);g2(239,46,214,36);g2(239,46,264,36);g2(214,36,200,22);g2(214,36,226,22);g2(264,36,252,22);g2(264,36,278,22);
  const no=(x,y,c,s)=>{caixa(x-5,y-5,12,11,c);letra(x-1,y-2,s,PRETO)};no(239,46,AMA,'?');no(213,34,'#4aa3ff','?');no(265,34,'#4aa3ff','?');[[199,20],[226,20],[252,20],[279,20]].forEach(([x,y],i)=>no(x,y,i%2?'#ff7a8a':'#5ee06a',i%2?'0':'1'));
  [30,76,156,330,390,440].forEach((x,i)=>arvore(x,2+i%3,'#4f8a2f'));[180,300,360].forEach(x=>moita(x,'#5fa03a'))}]];
const pronto=[];
function imagem(i){if(pronto[i])return pronto[i];const c=document.createElement('canvas');c.width=W;c.height=H;g=c.getContext('2d');semear(i+1);const [cor,,,f]=MUNDOS[i];ceu(cor);f();return pronto[i]=c.toDataURL()}
// A mata atlântica à noite, onde a cobra-coral vive de verdade: serrapilheira, samambaias, bromélias e vaga-lumes.
// O meio fica escuro e calmo, porque o título do jogo aparece por cima.
const COPA='#0c1a1f';
function mata(){const c=document.createElement('canvas'),A=44;c.width=W;c.height=H+A;g=c.getContext('2d');g.translate(0,A);semear(41);
  const n=16;for(let i=0;i<n;i++)R(0,-A+i*(CHAO+A)/n,W,(CHAO+A)/n+1,mix(COPA,'#1d5a50',(i/(n-1))**2));
  // três fileiras de troncos: quanto mais longe, mais perto da cor da névoa
  [['#17403f',26,3],['#123334',17,5],['#16393f',9,8]].forEach(([cor,q,w],f)=>{for(let i=0;i<q;i++){const x=(i+rnd()*.7)*W/q,l=w+Math.floor(rnd()*2);if(f===2&&x>150&&x<345)continue;for(let y=-A;y<CHAO;y+=2){const k=mix(COPA,cor,Math.min(1,Math.max(0,(y+36-f*3)/50)));R(x,y,l,2,k);if(y>-14)R(x+l-1,y,1,2,cla(k,.1*Math.min(1,(y+14)/60)))}R(x-1,CHAO-4,l+2,4,cor);R(x-2,CHAO-2,l+4,2,cor);
    if(f===2){for(let y=30;y<CHAO-6;y+=5+Math.floor(rnd()*6))R(x+1,y,2,1,esc(cor,.35));
      // bromélia no tronco: roseta de folhas em arco, com a flor vermelha no meio
      if(i%2===0){const y=26+Math.floor(rnd()*22),bx=x+Math.floor(l/2);[[-1,9,0],[1,9,0],[-1,7,.45],[1,7,.45],[-1,4,1],[1,4,1]].forEach(([d,k,q],m)=>{for(let t=0;t<=k;t++)R(bx+d*t,y-2-Math.sin(t/k*2.3)*(3+q*5)-t*(.15+q*.5),2,2,m<2?'#2a7a4c':m<4?'#3f9a58':'#58b868')});R(bx,y-13,2,11,'#ff4d6d');R(bx-1,y-12,4,1,'#ff7a5a');R(bx-1,y-9,4,1,'#ff7a5a');R(bx-2,y-1,6,3,'#2a7a4c')}}}});
  // cipós e a copa fechada lá em cima
  [[58,96,34],[352,402,30],[430,476,40],[2,44,28]].forEach(([a,b,q])=>{for(let x=a;x<=b;x++){const t=(x-a)/(b-a),y=-A+12+q*4*t*(1-t)*.8;R(x,y,1,2,'#1f4a3a');if(x%7===0)R(x-1,y+2,2,1,'#3f8a55')}});
  [['#0e2024',0,9],['#11292b',-7,7]].forEach(([cor,y,k],f)=>{for(let x=-6;x<W+8;x+=5){const r=4+Math.floor(rnd()*4),yy=-A+k+y+rnd()*7;disco(x,yy,r,cor);R(x-9,-A,18,Math.max(1,yy+A),cor);if(!f)for(let q=0;q<3;q++)R(x-r+rnd()*r*2,yy+rnd()*r,2,1,'#1f4a40')}});
  // chão de folhas secas
  chao('#2a1d1a','#4a3324');for(let i=0;i<230;i++){const x=rnd()*W,y=CHAO+1+rnd()*13,k=['#6a4326','#8a5a2e','#4f3524','#a8703f','#3a4a2a'][Math.floor(rnd()*5)];R(x,y,3,1,k);R(x+1,y-1,1,1,cla(k,.2))}
  // samambaias: folhas em arco com pinas dos dois lados
  [[18,17,'#2f8a4c'],[86,13,'#2a7a50'],[136,16,'#3a9a55'],[346,15,'#2f8a4c'],[398,18,'#3a9a55'],[452,14,'#2a7a50']].forEach(a=>sam(...a));
  // cogumelos e tronco caído com musgo
  [[106,CHAO],[111,CHAO+1],[372,CHAO]].forEach(([x,y])=>{R(x,y-3,2,3,CREME);R(x-2,y-5,6,2,'#ff9e64');R(x-1,y-6,4,1,'#ffc08a')});
  for(let i=0;i<17;i++){const x=rnd()*W,y=-10+rnd()*78;R(x-1,y,3,1,'#ffe27a30');R(x,y-1,1,3,'#ffe27a30');R(x,y,1,1,'#fff3a8')}
  return c.toDataURL()}
// Pedrinhas e capim que se repetem no chão da trilha, em tons que servem a todos os mundos.
function tufos(){const c=document.createElement('canvas');c.width=160;c.height=96;g=c.getContext('2d');semear(99);
  for(let i=0;i<46;i++)R(rnd()*156,rnd()*92,2+rnd()*3,1,rnd()>.5?'#ffffff12':'#00000038');
  for(let i=0;i<11;i++){const x=4+rnd()*150,y=6+rnd()*84;R(x,y,1,3,'#ffffff2e');R(x+2,y-1,1,4,'#ffffff22');R(x+4,y+1,1,2,'#ffffff2e')}return c.toDataURL()}
// Estrelas que se repetem no céu acima do cenário, nas telas largas.
function estrelas(){const c=document.createElement('canvas');c.width=240;c.height=120;g=c.getContext('2d');semear(17);for(let i=0;i<34;i++){const x=rnd()*238,y=rnd()*118;R(x,y,1,1,rnd()>.75?AMA:'#b8acd9');if(rnd()>.9){R(x-1,y,3,1,'#b8acd9');R(x,y-1,1,3,'#b8acd9')}}return c.toDataURL()}
// Põe os cenários em variáveis do CSS (--cen1 a --cen16), uma vez só, para as telas usarem como fundo.
let postos=false;
function preparar(){if(postos)return;postos=true;MUNDOS.forEach((m,i)=>document.documentElement.style.setProperty('--cen'+(i+1),`url(${imagem(i)})`));document.documentElement.style.setProperty('--estrelas',`url(${estrelas()})`);document.documentElement.style.setProperty('--mata',`url(${mata()})`);document.documentElement.style.setProperty('--tufos',`url(${tufos()})`)}
// Cores de cada mundo para o CSS: o horizonte e o chão escurecido, onde vai o texto.
const estilo=i=>{const [cor,c,c2]=MUNDOS[i],b=i===13?'#1f3a5a':c;return `--cen:var(--cen${i+1});--chao:${esc(b,.42)};--chao2:${esc(b,.15)};--grama:${c2}`};
// Os mesmos pincéis para outras cenas (a trilha do rio, em js/rio/cena.js): `com` aponta para outra tela enquanto `f` desenha.
const pincel={R,caixa,disco,tri,des,texto,letra,mix,cla,esc,nuvem,sam,jucara,arvore,moita,casa,sorte:()=>rnd(),com(ctx,n,f){const ag=g,ar=rnd;g=ctx;semear(n);try{return f()}finally{g=ag;rnd=ar}}};
return {preparar,estilo,imagem,total:MUNDOS.length,W,H,CHAO,pincel};
})();
