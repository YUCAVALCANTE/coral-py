// Coral.py: o motor do jogo. O conteúdo das lições fica em conteudo/.
{
const L=(pt,en)=>[pt,en];
const M=(p,code,opts,a,ex)=>({k:'mc',p,code,opts,a,ex});
const T=(p,code,ans,ex)=>({k:'tx',p,code,ans,ex});
const B=(p,ans,extra,ex)=>({k:'bd',p,ans,extra,ex});
const P={gap:L('Complete as lacunas','Fill in the blanks'),out:L('O que aparece na tela?','What does this print?'),tp:L('Qual é o tipo deste valor?','What is the type of this value?'),pick:L('Qual opção está correta?','Which option is correct?'),typ:L('Digite o que aparece na tela','Type what gets printed')};
const NADA=L('Nada','Nothing'),ERRO=L('Dá erro','Error');
let UNITS=[],ALL=[];
const UI={pt:{sub:'Do primeiro print aos pacotes de dados, uma lição por vez.',of:'de',lessons:'lições concluídas',unit:'Mundo',start:'Jogar',lock:'Termine a lição anterior para liberar esta.',stDone:'concluída',stLock:'bloqueada',newIdea:'Nova ideia',got:'Entendi',check:'Verificar',cont:'Continuar',proxima:'Próxima lição',aoMapa:'Voltar ao mapa',right:['Isso aí!','Mandou bem!','Perfeito!','Boa!'],wrong:'Quase!',ans:'Resposta certa:',typeHere:'Digite aqui',typeLinhas:'Uma linha depois da outra, separadas por espaço',typeLinhasTx:'Aparece mais de uma linha: escreva todas, na ordem, separadas por um espaço (ex.: 1 2 3).',tap:'Toque nos blocos na ordem certa',done:'Fase completa!',doneTx:'Cada lição feita deixa a próxima liberada.',fail:'Acabaram os corações',failTx:'Sem problema: revise a ideia e tente de novo.',retry:'Tentar de novo',back:'Voltar à trilha',xp:'XP',acc:'Acertos',streak:'Sequência',soon:'Para depois da trilha',fonte:'Fonte',fontePix:'pixelada',fonteLeg:'legível',cert:'Certificado',certT:'Seu certificado',certTx:'Você terminou as 48 lições! Escreva o nome que vai aparecer no certificado.',certProva:'No primeiro certificado, há uma prova curta: 10 perguntas, sem pressa.',certNome:'Nome',certCodigo:'Código de validação',certCarga:'Carga horária: {n} horas',certConfira:'Confira a autenticidade em yucavalcante.com/code-fauna/validar/',certEntrar:'Entre com a sua conta Code Fauna para emitir o certificado com código de validação. Qualquer pessoa confere o código no validador da Code Fauna.',certSemCodigo:'Baixar sem código',certSemCodigoTx:'O certificado sem código não pode ser validado.',certFalta:'A sua conta ainda não tem as {m} lições salvas. Faltam {n}. Jogou em outro aparelho sem entrar? Termine as lições com a conta e tente de novo.',certErro:'Não deu para emitir agora. Tente de novo em instantes.',certNomeCurto:'O nome precisa ter de 2 a 80 letras.',certEmitindo:'Emitindo…',certPronto:'Certificado emitido e baixado. Código:',certValidar:'Abrir no validador',certBaixar:'Baixar certificado',certFechar:'Fechar',certL1:'Certificado de conclusão',certL2:'concluiu a trilha completa do Coral.py:',certL3:'16 mundos e 48 lições de Python, do print à árvore de decisão.',certData:'Em',legal:'Ao entrar, você concorda com os <a href="termos.html">termos de uso</a> e a <a href="privacidade.html">política de privacidade</a>.',privacidade:'Privacidade',termos:'Termos',creditos:'Créditos',numeros:'Números abertos',baixar:'Baixar meus dados',apagar:'Apagar minha conta',apagarT:'Apagar sua conta?',apagarTx:'Isso apaga sua conta e todo o progresso salvo na nuvem, na hora e de vez, no Silk.web e no Coral.py (a conta é a mesma). Não dá para desfazer. O progresso guardado neste navegador também é apagado.',apagarSim:'Apagar de vez',apagarNao:'Cancelar',apagado:'Conta apagada. Obrigado por ter jogado!',apagarErro:'Não deu para apagar agora. Tente de novo em instantes.',metricas:'Métricas anônimas',ligadas:'ligadas',desligadas:'desligadas',ligar:'ligar',desligar:'desligar',gapTap:'Toque nos blocos para preencher as lacunas, na ordem.',treinar:'Treinar',treinarTx:'{n} para revisar',treinoFim:'Treino feito!',treinoTx:'Revisar o que você já viu é o que faz ficar na memória.',nivelBtn:'Já sei um pouco de Python',nivelFim:'Você pulou {n} mundos!',nivelZero:'Melhor começar do começo: o primeiro mundo é rapidinho.',nivelTx:'2 perguntas de cada um dos 8 primeiros mundos. Cada mundo acertado por inteiro, em sequência, fica concluído.',desafio:'Desafio',rodar:'▶ Rodar',conferir:'Conferir',verSol:'Ver solução',saidaT:'Saída',esperado:'Saída esperada',pyFalha:'O Python não baixou. Pode ser a internet, ou uma rede que bloqueia o jsDelivr, de onde ele vem. O seu código está guardado, e esta tentativa não conta como erro.',pyLento:'O Python está demorando para baixar. Pode esperar mais um pouco ou tentar de novo.',carregandoPy:'Carregando o Python (só na primeira vez; pode levar alguns segundos)…',rodando:'Rodando…',desafioOk:'Desafio concluído!',desafioQuase:'Ainda não: compare a sua saída com a esperada.',tempo:'O código demorou mais de 10 segundos e foi parado. Tem algum laço que nunca termina?',desafioLock:'Termine as lições deste mundo para liberar o desafio.',editorDica:'Escreva e rode Python de verdade. Tab indenta; para sair do editor pelo teclado, aperte Esc e depois Tab.',pyDica:'Escreva o código e rode quantas vezes quiser. Verificar confere a saída. Ctrl+Enter também verifica; Tab indenta, Esc e depois Tab sai do editor.',pyDeNovo:'Compare a sua saída com a esperada. Ele volta no fim da lição, com o seu código, para você tentar de novo.',recomecar:'Recomeçar',artigo:'Ler o artigo completo no Medium',lkVoos:'Painel de atrasos de voos',lkComex:'Painel do comércio exterior',lkTruques:'10 truques de Python (em inglês)',soonTx:'Para praticar, instale o Python (ou abra o Google Colab, que é grátis e roda no navegador) e refaça as lições com os mesmos dados. Os painéis abaixo usam esses dados.',reset:'Apagar progresso',resetQ:'Toque de novo para apagar tudo',saved:'O progresso fica salvo neste navegador.',quit:'Sair da lição',all:'Trilha completa! Pratique de novo quando quiser.',cont2:'Continuar?',helpQ:'Opa! Vi que você errou essa. Quer que eu explique?',helpYes:'Sim, explica',helpNo:'Agora não',helpT:'A Coral explica',youSaid:'Você respondeu:',right2:'O certo é:',why:'Por quê:',recap:'Relembrando a ideia desta fase:',next:'próximo:',lessons2:'lições',som:'Som',welT:'Aprenda Python jogando, do zero',welTx:'Comece agora: a primeira lição é livre, sem conta. Para continuar, entre com uma conta grátis. O que você já fez vai junto, e o progresso fica salvo em qualquer aparelho.',semConta:'Começar',ouConta:'ou entre para salvar na nuvem:',entrarCurto:'Entrar',convT:'Quer guardar seu progresso?',convTx:'Entre com um clique e o seu progresso fica salvo na sua conta, em qualquer aparelho. É grátis, e o que você já fez aqui vai junto.',convNao:'Agora não',salvarNuvem:'Entrar para salvar na nuvem',withGh:'Entrar com GitHub',withGo:'Entrar com Google',voltarCF:'Voltar para a Code Fauna',metaT:'Meta do dia',metaOk:'Meta do dia cumprida!',metaMudar:'Mudar meta',metaNova:'Nova meta: {n} por dia (lições, treinos ou desafios).',protTx:'Proteções da sequência: {n}. Se você perder um dia, uma proteção salva a sequência. Você ganha uma a cada 7 dias seguidos (no máximo 2).',protGanhou:'7 dias seguidos! Você ganhou uma proteção da sequência.',protUsou:'Uma proteção salvou sua sequência. Bom te ver de volta!',lembrete:'Lembrete diário',lembreteT:'Lembrete na sua agenda',lembreteTx:'Escolha um horário. O arquivo abre na agenda do celular ou do computador (Google Agenda, Apple, Outlook) e avisa todo dia. Para parar, é só apagar o evento.',lembreteHora:'Horário',lembreteBaixar:'Adicionar à agenda',lembreteOk:'Arquivo baixado: abra para adicionar à agenda.',lembreteEv:'Coral.py: hora da lição',lembreteDesc:'Uma lição por dia mantém sua sequência viva.',recargaTx:'Sem recomeçar do zero: releia a ideia e continue de onde parou.',recargaBtn:'Continuar com 3 corações',dica:'Dica',dicaPecas:'Peças que a solução usa:',dicaEsq:'O esqueleto da solução (troque cada ... pelo que falta):',erroPt:'Traduzindo o erro:',withMs:'Entrar com Microsoft',priv:'Guardamos o seu nome, e-mail, foto do perfil e progresso, só para salvar o seu jogo. Não mandamos e-mails. Dá para baixar ou apagar tudo quando quiser.',pedeT:'Entre para continuar',pedeTx:'A primeira lição é livre. Para continuar, entre com a sua conta: é grátis, e o que você já fez neste aparelho vai junto.',mesmaConta:'Entre sempre com a mesma conta. Com outro e-mail, o jogo abre uma conta separada, sem o seu progresso.',entrarNaoDeu:'Não deu para entrar',contaDenovo:'Tentar de novo',units:'mundos',loading:'Carregando sua trilha…',cloud:'Progresso salvo na sua conta',logout:'Sair',sairManter:'Sair e manter o progresso aqui',sairFalha:'A conta não respondeu, então o último progresso ainda não subiu. Se sair agora, ele continua neste aparelho e sobe quando você entrar de novo',resetConta:'Apagar progresso neste aparelho e na conta',offline:'Sem conexão com a conta agora: o progresso fica neste aparelho e sobe quando voltar.'},
en:{sub:'From your first print to the data packages, one lesson at a time.',of:'of',lessons:'lessons done',unit:'World',start:'Play',lock:'Finish the previous lesson to unlock this one.',stDone:'done',stLock:'locked',newIdea:'New idea',got:'Got it',check:'Check',cont:'Continue',proxima:'Next lesson',aoMapa:'Back to the map',right:['Nice!','Well done!','Perfect!','Great!'],wrong:'Almost!',ans:'Correct answer:',typeHere:'Type here',typeLinhas:'One line after another, separated by spaces',typeLinhasTx:'More than one line is logged: type them all, in order, separated by a space (e.g. 1 2 3).',tap:'Tap the blocks in the right order',done:'Level clear!',doneTx:'Every lesson you finish unlocks the next one.',fail:'Out of hearts',failTx:'No problem: review the idea and try again.',retry:'Try again',back:'Back to the trail',xp:'XP',acc:'Accuracy',streak:'Streak',soon:'After the trail',fonte:'Font',fontePix:'pixel',fonteLeg:'readable',cert:'Certificate',certT:'Your certificate',certTx:'You finished all 48 lessons! Type the name to show on the certificate.',certProva:'For your first certificate, there is a short test: 10 questions, no rush.',certNome:'Name',certCodigo:'Verification code',certCarga:'Workload: {n} hours',certConfira:'Verify at yucavalcante.com/code-fauna/validar/',certEntrar:'Sign in with your Code Fauna account to issue the certificate with a verification code. Anyone can check the code on the Code Fauna validator.',certSemCodigo:'Download without code',certSemCodigoTx:'A certificate without a code cannot be verified.',certFalta:'Your account does not have all {m} lessons saved yet. {n} to go. Played on another device without signing in? Finish the lessons with your account and try again.',certErro:'Could not issue it right now. Try again in a moment.',certNomeCurto:'The name must have 2 to 80 letters.',certEmitindo:'Issuing…',certPronto:'Certificate issued and downloaded. Code:',certValidar:'Open in the validator',certBaixar:'Download certificate',certFechar:'Close',certL1:'Certificate of completion',certL2:'completed the full Coral.py trail:',certL3:'16 worlds and 48 Python lessons, from print to decision trees.',certData:'On',legal:'By signing in, you agree to the <a href="termos.html#en">terms of use</a> and the <a href="privacidade.html#en">privacy policy</a>.',privacidade:'Privacy',termos:'Terms',creditos:'Credits',numeros:'Open numbers',baixar:'Download my data',apagar:'Delete my account',apagarT:'Delete your account?',apagarTx:'This deletes your account and all progress saved in the cloud, immediately and permanently, on both Silk.web and Coral.py (it is the same account). It cannot be undone. Progress stored in this browser is deleted too.',apagarSim:'Delete permanently',apagarNao:'Cancel',apagado:'Account deleted. Thanks for playing!',apagarErro:'Could not delete right now. Try again in a moment.',metricas:'Anonymous metrics',ligadas:'on',desligadas:'off',ligar:'turn on',desligar:'turn off',gapTap:'Tap the blocks to fill the blanks, in order.',treinar:'Practice',treinarTx:'{n} to review',treinoFim:'Practice done!',treinoTx:'Reviewing what you have already seen is what makes it stick.',nivelBtn:'I already know some Python',nivelFim:'You skipped {n} worlds!',nivelZero:'Better start from the beginning: the first world is quick.',nivelTx:'2 questions from each of the first 8 worlds. Each world you get fully right, in a row, is marked as done.',desafio:'Challenge',rodar:'▶ Run',conferir:'Check',verSol:'Show solution',saidaT:'Output',esperado:'Expected output',pyFalha:'Python did not download. It may be your connection, or a network that blocks jsDelivr, where it comes from. Your code is safe, and this try does not count as a mistake.',pyLento:'Python is taking a while to download. You can wait a little longer or try again.',carregandoPy:'Loading Python (first time only; it may take a few seconds)…',rodando:'Running…',desafioOk:'Challenge complete!',desafioQuase:'Not yet: compare your output with the expected one.',tempo:'The code took more than 10 seconds and was stopped. Is there a loop that never ends?',desafioLock:'Finish this world’s lessons to unlock the challenge.',editorDica:'Write and run real Python. Tab indents; to leave the editor with the keyboard, press Esc, then Tab.',pyDica:'Write the code and run it as often as you like. Check compares the output. Ctrl+Enter also checks; Tab indents, Esc then Tab leaves the editor.',pyDeNovo:'Compare your output with the expected one. It comes back at the end of the lesson, with your code, so you can try again.',recomecar:'Start over',artigo:'Read the full article on Medium (Portuguese)',lkVoos:'Flight delays dashboard',lkComex:'Foreign trade dashboard',lkTruques:'10 Python tricks',soonTx:'To practise, install Python (or open Google Colab, which is free and runs in the browser) and redo the lessons with the same data. The dashboards below use it.',reset:'Reset progress',resetQ:'Tap again to erase everything',saved:'Progress is saved in this browser.',quit:'Leave lesson',all:'Trail complete! Practise again any time.',cont2:'Continue?',helpQ:'Oops! I saw that one slipped. Want me to explain?',helpYes:'Yes, explain',helpNo:'Not now',helpT:'Coral explains',youSaid:'You answered:',right2:'The right answer is:',why:'Why:',recap:'A reminder of this level’s idea:',next:'next:',lessons2:'lessons',som:'Sound',welT:'Learn Python by playing, from scratch',welTx:'Start now: the first lesson is open, no account needed. To continue, sign in with a free account. What you have done comes along, and your progress is saved on any device.',semConta:'Start',ouConta:'or sign in to save to the cloud:',entrarCurto:'Sign in',convT:'Want to keep your progress?',convTx:'Sign in with one click and your progress is saved to your account, on any device. It is free, and what you have done here comes along.',convNao:'Not now',salvarNuvem:'Sign in to save to the cloud',withGh:'Sign in with GitHub',withGo:'Sign in with Google',voltarCF:'Back to Code Fauna',metaT:'Daily goal',metaOk:'Daily goal reached!',metaMudar:'Change goal',metaNova:'New goal: {n} a day (lessons, practice or challenges).',protTx:'Streak shields: {n}. If you miss a day, a shield saves your streak. You earn one every 7 days in a row (2 at most).',protGanhou:'7 days in a row! You earned a streak shield.',protUsou:'A shield saved your streak. Good to see you back!',lembrete:'Daily reminder',lembreteT:'Reminder in your calendar',lembreteTx:'Pick a time. The file opens in your phone or computer calendar (Google Calendar, Apple, Outlook) and reminds you every day. To stop, just delete the event.',lembreteHora:'Time',lembreteBaixar:'Add to calendar',lembreteOk:'File downloaded: open it to add it to your calendar.',lembreteEv:'Coral.py: lesson time',lembreteDesc:'One lesson a day keeps your streak alive.',recargaTx:'No starting over: reread the idea and continue where you stopped.',recargaBtn:'Continue with 3 hearts',dica:'Hint',dicaPecas:'Pieces the solution uses:',dicaEsq:'The skeleton of the solution (replace each ... with what is missing):',erroPt:'What the error means:',withMs:'Sign in with Microsoft',priv:'We keep your name, e-mail, profile picture and progress, only to save your game. We send no e-mails. You can download or delete everything whenever you like.',pedeT:'Sign in to continue',pedeTx:'The first lesson is open to everyone. To continue, sign in with your account: it is free, and what you have done on this device comes along.',mesmaConta:'Always sign in with the same account. With another e-mail, the game opens a separate account, without your progress.',entrarNaoDeu:'Could not sign in',contaDenovo:'Try again',units:'worlds',loading:'Loading your trail…',cloud:'Progress saved to your account',logout:'Sign out',sairManter:'Sign out and keep progress here',sairFalha:'The account did not respond, so your latest progress has not been uploaded yet. If you sign out now, it stays on this device and uploads when you sign in again',resetConta:'Reset progress on this device and in the account',offline:'Cannot reach your account right now: progress stays on this device and syncs when it is back.'}};
const PX=(rows,pal,cls='ic')=>{let r='';rows.forEach((row,y)=>{const cs=[...row].map((ch,x)=>{if(ch==='.')return null;const f=pal[ch];return typeof f==='function'?f(x,y):f});for(let x=0;x<cs.length;){if(!cs[x]){x++;continue}let w=1;while(cs[x+w]===cs[x])w++;r+=`<rect x="${x}" y="${y}" width="${w}" height="1" fill="${cs[x]}"/>`;x+=w}});return `<svg viewBox="0 0 ${rows[0].length} ${rows.length}" class="${cls}" shape-rendering="crispEdges" aria-hidden="true">${r}</svg>`};
const CC={c:'currentColor'};
const HEART=['.RR.RR.','RWRRRRR','RRRRRRR','.RRRRR.','..RRR..','...R...'];
const I={heart:PX(HEART,{R:'#ff4d6d',W:'#ffd0da'}),heart0:PX(HEART,{R:'#3a2d5c',W:'#3a2d5c'}),
star:PX(['...Y...','...Y...','YYYYYYY','.YYYYY.','..YYY..','.YY.YY.','YY...YY'],{Y:'#ffd43b'}),
escudo:PX(['OOOOOO','OYYYYO','OYOOYO','OYOOYO','.OYYO.','..OO..'],{O:'#4aa3ff',Y:'#bfe0ff'}),
flame:PX(['..O...','..OO..','.OOO.O','.OYOOO','OOYYOO','OYYYYO','OYYYYO','.OOOO.'],{O:'#ff8a1f',Y:'#ffd43b'}),
check:PX(['.......c','......cc','c....cc.','cc..cc..','.cccc...','..cc....'],CC),
lock:PX(['..ccc..','.c...c.','.c...c.','ccccccc','ccc.ccc','ccc.ccc','ccccccc','ccccccc'],CC),
play:PX(['cc....','cccc..','cccccc','cccccc','cccc..','cc....'],CC),
trofeu:PX(['ccccccc','ccccccc','.ccccc.','..ccc..','...c...','..ccc..','.ccccc.'],CC),
x:PX(['cc...cc','.cc.cc.','..ccc..','..ccc..','.cc.cc.','cc...cc'],CC),
som:PX(['...c....','..cc..c.','cccc.c.c','cccc.c.c','cccc.c.c','..cc..c.','...c....'],CC),
ms:'<svg viewBox="0 0 23 23" aria-hidden="true"><path fill="#f35325" d="M1 1h10v10H1z"/><path fill="#81bc06" d="M12 1h10v10H12z"/><path fill="#05a6f0" d="M1 12h10v10H1z"/><path fill="#ffba08" d="M12 12h10v10H12z"/></svg>',
google:'<svg viewBox="0 0 48 48" aria-hidden="true"><path fill="#EA4335" d="M24 9.5c3.54 0 6.71 1.22 9.21 3.6l6.85-6.85C35.9 2.38 30.47 0 24 0 14.62 0 6.51 5.38 2.56 13.22l7.98 6.19C12.43 13.72 17.74 9.5 24 9.5z"/><path fill="#4285F4" d="M46.98 24.55c0-1.57-.15-3.09-.38-4.55H24v9.02h12.94c-.58 2.96-2.26 5.48-4.78 7.18l7.73 6c4.51-4.18 7.09-10.36 7.09-17.65z"/><path fill="#FBBC05" d="M10.53 28.59c-.48-1.45-.76-2.99-.76-4.59s.27-3.14.76-4.59l-7.98-6.19C.92 16.46 0 20.12 0 24c0 3.88.92 7.54 2.56 10.78l7.97-6.19z"/><path fill="#34A853" d="M24 48c6.48 0 11.93-2.13 15.89-5.81l-7.73-6c-2.15 1.45-4.92 2.3-8.16 2.3-6.26 0-11.57-4.22-13.47-9.91l-7.98 6.19C6.51 42.62 14.62 48 24 48z"/></svg>',
mudo:PX(['...c....','..cc....','cccc.c.c','cccc..c.','cccc.c.c','..cc....','...c....'],CC),
gh:'<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 .5C5.7.5.5 5.7.5 12c0 5.1 3.3 9.4 7.9 10.9.6.1.8-.2.8-.6v-2c-3.2.7-3.9-1.5-3.9-1.5-.5-1.3-1.3-1.7-1.3-1.7-1-.7.1-.7.1-.7 1.2.1 1.8 1.2 1.8 1.2 1 1.8 2.8 1.3 3.5 1 .1-.8.4-1.3.7-1.6-2.6-.3-5.3-1.3-5.3-5.7 0-1.3.5-2.3 1.2-3.1-.1-.3-.5-1.5.1-3.1 0 0 1-.3 3.3 1.2a11.5 11.5 0 0 1 6 0C17.3 4.7 18.3 5 18.3 5c.7 1.6.2 2.8.1 3.1.8.8 1.2 1.8 1.2 3.1 0 4.4-2.7 5.4-5.3 5.7.4.4.8 1.1.8 2.2v3.3c0 .3.2.7.8.6A11.5 11.5 0 0 0 23.5 12C23.5 5.7 18.3.5 12 .5z"/></svg>'};
// Cobra-coral-verdadeira da mata atlântica (Micrurus corallinus): focinho preto, faixa creme atrás do olho
// e anéis vermelhos largos separados por um preto entre dois cremes finos. Cada quadro muda a ponta da cauda e a onda do corpo.
const SNK={R:'#d92b26',a:'#ff6a4d',r:'#96191f',K:'#241c33',k:'#5a4d78',q:'#120c1f',C:'#f7e6bd',c:'#fffbe8',d:'#c9a873',A:'#ffc53d',W:'#ffffff',O:'#120c1f',T:'#ff7a9a',S:'#07040f88'};
const SNAKE_W=46,SNAKE_H=36,SNAKE_FR=5;
// linha central em curvas suaves; o corpo afina na cauda. O trecho da frente é pintado por cima do de trás.
function snakeBody(ph){
  const on=(k,a=.5)=>a*Math.sin(ph+k),c=[[31,9.5],[26.6,11.6],[24.4,15.8],[26.4,20.4],[29.4,24.4],[28.6,29],[22,31.4+on(0,.3)],[14.4,30.4],[7.4,28.4+on(1,.3)],[4.6,24.4],[9,20.8+on(2,.3)],[16,20.6],[22.5,22.6],[30,23.2+on(3,.3)],[37,21.8],[41.8,23.8],[42.8,27.6],[40.4,30.8+on(0,.3)],[36.6,32.6+on(1,.4)],[33.4,33+on(2,.9)]],p=[];
  for(let i=0;i<c.length-1;i++){const a=c[Math.max(i-1,0)],b=c[i],e=c[i+1],f=c[Math.min(i+2,c.length-1)];
    for(let t=0;t<1;t+=.04){const q=(u,v,w,z)=>.5*(2*v+(w-u)*t+(2*u-5*v+4*w-z)*t*t+(3*v-u-3*w+z)*t*t*t);p.push([q(a[0],b[0],e[0],f[0]),q(a[1],b[1],e[1],f[1]),i])}}
  const L=[0];for(let i=1;i<p.length;i++)L.push(L[i-1]+Math.hypot(p[i][0]-p[i-1][0],p[i][1]-p[i-1][1]));
  const tot=L[L.length-1],raio=s=>s<.62?2.75:2.75-(s-.62)/.38*1.75,anel=[['K',2.2],['C',1.2],['R',5.4],['C',1.2]],per=10,cor=l=>{if(l>tot-14.6)return (tot-l)%3.6<2.3?'K':'C';let m=l%per;for(const[k,w]of anel){if(m<w)return k;m-=w}return 'C'};
  const g=Array.from({length:SNAKE_H},()=>Array(SNAKE_W).fill('.')),onde=g.map(l=>l.map(()=>-1)),TOM={R:'aRr',K:'kKq',C:'cCd'};
  // primeiro o arco do fundo e a cauda; depois, por cima, o pescoço e o laço da frente
  [[9,20],[0,9.01]].forEach(([i0,i1])=>{const n=[];p.forEach((pt,i)=>{if(pt[2]>=i0&&pt[2]<i1)n.push(i)});
    for(let y=0;y<SNAKE_H;y++)for(let x=0;x<SNAKE_W;x++){let b=null;n.forEach(i=>{const dx=x+.5-p[i][0],dy=y+.5-p[i][1],r=raio(L[i]/tot),v=Math.hypot(dx,dy);if(v<=r+1&&(!b||v-r<b.v))b={v:v-r,l:L[i],s:(dx*-.45+dy*-.9)/r}});
      if(!b)continue;if(b.v>0){if(onde[y][x]>=0&&Math.abs(onde[y][x]-b.l)>12)g[y][x]='q';continue}onde[y][x]=b.l;g[y][x]=TOM[cor(b.l)][b.s>.42?0:b.s<-.45?2:1]}});
  return g.map(l=>l.join(''))}
const CABECA={x:28,y:2,
 feliz:['....kkkkkkk......','..cckKKKKKKkk....','.cCCKKAAAAKKKkk..','kcCCKAOWWOAKKKKk.','KCCCKAOWOOAKKKKk.','KCCCKAOOOOAKKKKK.','KCqdKKAAAAKKKKKK.','.qCqKKKKKKKKKqq..','..dCqqqqqqqqqC...','....dCCCCCCdd....'],
 triste:['....kkkkkkk......','..cckKKKKKKkk....','.cCCKKKKKKKKKkk..','kcCCKqqqqKKKKKKk.','KCCCKAAAAqqKKKKk.','KCCCKAOWWOAKKKKK.','KCCdKKAAAAKKKKKK.','.qCCKKKKKqqqqqq..','..dCqqqqqCCCCq...','....dCCCCCCdd....']};
const snakeHead=(mood,v)=>{const h=(mood==='sad'?CABECA.triste:CABECA.feliz).slice();
  if(v==='blink'){h[2]='.cCCKKKKKKKKKkk..';h[3]='kcCCKKKKKKKKKKKk.';h[4]='KCCCKAKKKKAKKKKk.';h[5]='KCCCKKAAAAKKKKKK.';h[6]='KCqdKKKKKKKKKKKK.'}
  if(v==='tongue'){h[6]=h[6]+'T';h[7]='.qCqKKKKKKKKKqqT.';h[8]='..dCqqqqqqqqqC..T'}
  const o='.'.repeat(SNAKE_W);return Array.from({length:SNAKE_H},(_,y)=>{const l=h[y-CABECA.y];return l?('.'.repeat(CABECA.x)+l+o).slice(0,SNAKE_W):o})};
let SNAKE_FRAMES=null;
const snakeFrames=()=>SNAKE_FRAMES||(SNAKE_FRAMES=Array.from({length:SNAKE_FR},(_,i)=>PX(snakeBody(i/SNAKE_FR*2*Math.PI),SNK,'snake sb')));
// Cobra inteira parada (quadro 0 + cabeça), para o certificado
const snakeRows=mood=>{const b=snakeBody(0),h=snakeHead(mood);return b.map((r,y)=>[...r].map((ch,x)=>h[y][x]!=='.'?h[y][x]:ch).join(''))};
const CEN=window.CoralCenarios;CEN.preparar();
const snake=(mood,cls)=>`<span class="sn${cls?' '+cls:''}" aria-hidden="true">${snakeFrames().join('')}${PX(snakeHead(mood),SNK,'snake sh')}${PX(snakeHead(mood,'blink'),SNK,'snake sh f-blink')}${mood==='sad'?'':PX(snakeHead(mood,'tongue'),SNK,'snake sh f-tongue')}</span>`;
// Progressão: XP para chegar a cada nível e o título de cada um
const LV=[0,25,60,110,180,270,380,520,700,860,1300,1700];
const LVN={pt:['Ovo','Filhote','Aprendiz','Caça-bugs','Encanta-loops','Doma-dados','Fera dos gráficos','Lenda Python','Mestre Coral','Voz da selva','Oráculo dos dados','Realeza Coral'],en:['Egg','Hatchling','Apprentice','Bug hunter','Loop charmer','Data tamer','Chart beast','Python legend','Coral master','Voice of the jungle','Data oracle','Coral royalty']};
const nivel=xp=>{let i=0;while(i+1<LV.length&&xp>=LV[i+1])i++;return i};
const scene=()=>'<div class="scene" aria-hidden="true"></div>';
let ATIVOS=null;
let SOM=true;try{SOM=localStorage.getItem('trilha-python-som')!=='0'}catch(e){}
// Sons: continuam 8-bit (onda de pulso, como nos consoles antigos), mas com ataque suave para não estalar,
// uma segunda voz (baixo em onda triangular) nos jingles, vibrato nas notas longas e um eco curto que dá profundidade.
let AC=null,SFX_OUT=null;const PULSO={};
function sfxInit(){AC=AC||new (window.AudioContext||window.webkitAudioContext)();if(AC.state==='suspended')AC.resume();if(SFX_OUT)return;
  const mestre=AC.createGain(),filtro=AC.createBiquadFilter(),comp=AC.createDynamicsCompressor(),eco=AC.createDelay(),volta=AC.createGain(),molhado=AC.createGain();
  mestre.gain.value=.45;filtro.type='lowpass';filtro.frequency.value=6500;eco.delayTime.value=.11;volta.gain.value=.25;molhado.gain.value=.2;
  mestre.connect(filtro).connect(comp).connect(AC.destination);mestre.connect(eco);eco.connect(volta).connect(eco);eco.connect(molhado).connect(filtro);
  [.125,.25,.5].forEach(d=>{const n=32,re=new Float32Array(n),im=new Float32Array(n);for(let k=1;k<n;k++)re[k]=2*Math.sin(k*Math.PI*d)/(k*Math.PI);PULSO[d]=AC.createPeriodicWave(re,im)});
  SFX_OUT=mestre}
// uma nota: f = frequência (ou [de, para] para deslizar), d = duração, v = volume, w = 'tri' ou largura do pulso
function nota(t,f,d,v,w=.25,vib=0){const o=AC.createOscillator(),g=AC.createGain(),[f0,f1]=Array.isArray(f)?f:[f,f];
  if(w==='tri')o.type='triangle';else o.setPeriodicWave(PULSO[w]);
  o.frequency.setValueAtTime(f0,t);if(f1!==f0)o.frequency.exponentialRampToValueAtTime(f1,t+d*.9);
  if(vib){const l=AC.createOscillator(),lg=AC.createGain();l.frequency.value=6;lg.gain.setValueAtTime(0,t);lg.gain.linearRampToValueAtTime(f0*vib,t+d*.6);l.connect(lg).connect(o.frequency);l.start(t);l.stop(t+d)}
  g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(v,t+.004);g.gain.setValueAtTime(v,t+Math.min(.03,d*.3));g.gain.exponentialRampToValueAtTime(.0008,t+d);
  o.connect(g).connect(SFX_OUT);o.start(t);o.stop(t+d+.02)}
const N=s=>440*Math.pow(2,s/12); // semitons a partir do Lá 440
const SONS={
  tap:t=>nota(t,[N(10),N(5)],.04,.2,.125),
  ok:t=>{nota(t,N(14),.07,.07);nota(t+.07,N(19),.26,.07,.25,.01);nota(t+.07,N(7),.26,.05,'tri')},
  bad:t=>{nota(t,[N(-2),N(-9)],.16,.07,.5);nota(t+.16,[N(-9),N(-14)],.3,.07,.5,.02);nota(t,N(-21),.46,.08,'tri')},
  go:t=>[3,7,10,15].forEach((s,i)=>nota(t+i*.05,N(s),i===3?.14:.06,.06,.25)),
  win:t=>{[3,7,10].forEach((s,i)=>{nota(t+i*.1,N(s),.1,.065);nota(t+i*.1,N(s-24),.1,.07,'tri')});nota(t+.3,N(15),.5,.07,.25,.012);nota(t+.3,N(19),.5,.04,.125,.012);nota(t+.3,N(-9),.5,.08,'tri')},
  up:t=>{[3,7,10,15,10,15].forEach((s,i)=>nota(t+i*.08,N(s),i===5?.45:.08,.065,.25,i===5?.012:0));[-21,-14,-9].forEach((s,i)=>nota(t+i*.16,N(s),.16,.08,'tri'));nota(t+.4,N(-9),.45,.08,'tri')},
  over:t=>{[[-2,.2],[-5,.2],[-9,.2],[-14,.6]].reduce((tt,[s,d],i)=>{nota(tt,N(s),d,.065,.5,i===3?.02:0);nota(tt,N(s-12),d,.08,'tri');return tt+d},t)}
};
// A voz do bicho (js/voz.js) tem controle próprio; quem já jogava sem som continua sem som. O botão do topo cala tudo.
const VOZ=window.VozDoBicho;VOZ.ligar((()=>{try{const v=localStorage.getItem('trilha-python-bicho');return v===null?SOM:v!=='0'}catch(e){return SOM}})());
const algumSom=()=>SOM||VOZ.ligada(),LIG=()=>tr(L('ligado','on')),DESL=()=>tr(L('desligado','off'));
function guardarSons(jogo,bicho){SOM=jogo;VOZ.ligar(bicho);try{localStorage.setItem('trilha-python-som',jogo?'1':'0');localStorage.setItem('trilha-python-bicho',bicho?'1':'0')}catch(e){}}
document.addEventListener('click',e=>{if(e.target.closest&&e.target.closest('.sn'))VOZ.falar()});
function sfx(k){if(!SOM)return;try{sfxInit();SONS[k](AC.currentTime+.01)}catch(e){}}
// Conteúdo: cada mundo é um arquivo em conteudo/mundos/, listado em conteudo/indice.json.
// Os textos vêm como {pt, en}; aqui viram [pt, en], o formato que o resto do jogo usa.
const conv=x=>x&&typeof x==='object'&&!Array.isArray(x)&&'pt' in x?[x.pt,x.en]:x;
function deJson(m){return {c:m.cor,f:m.corTexto,t:conv(m.titulo),d:conv(m.descricao),art:m.artigo,desafio:m.desafio&&Object.assign({},m.desafio,{titulo:conv(m.desafio.titulo),enunciado:conv(m.desafio.enunciado)}),ls:m.licoes.map(l=>({id:l.id,t:conv(l.titulo),
  cards:l.cartoes.map(c=>({h:conv(c.titulo),tx:conv(c.texto),code:c.codigo,fig:c.grafico})),
  qs:l.exercicios.map(e=>{const b={id:e.id,p:conv(e.pergunta),code:e.codigo,ex:conv(e.explicacao)};
    if(e.tipo==='escolha')return Object.assign(b,{k:'mc',opts:e.opcoes.map(conv),a:e.certa});
    if(e.tipo==='digitar')return Object.assign(b,{k:'tx',ans:e.resposta});
    if(e.tipo==='lacuna')return Object.assign(b,{k:'gap',gaps:e.lacunas,extra:e.extras||[]});
    if(e.tipo==='python')return Object.assign(b,{k:'py',ini:e.inicial,sol:e.solucao,out:e.saida});
    return Object.assign(b,{k:'bd',ans:e.blocos,extra:e.extras||[]})})}))}}
async function carregarConteudo(){
  const pega=u=>fetch(u).then(r=>{if(!r.ok)throw new Error(u+' '+r.status);return r.json()});
  const [ind,dados]=await Promise.all([pega('conteudo/indice.json'),pega('conteudo/dados.json'),RIO.carregar()]);
  DADOS=dados;UNITS=(await Promise.all(ind.mundos.map(n=>pega('conteudo/mundos/'+n)))).map(deJson);
  ALL=[];UNITS.forEach((u,ui)=>u.ls.forEach(l=>ALL.push(Object.assign(l,{u,ui,g:ALL.length}))));
  ALL.forEach(l=>l.qs.forEach(q=>{QL[q.id]=l;QM[q.id]=l.ui}));
}
const QL={},QM={};
// Gráficos das lições: estilo normal (não pixelado), com os dados reais embutidos em DADOS.
let DADOS=null;
const FC={grid:'#e5e7eb',axis:'#9ca3af',ink:'#1f2937',a:'#2563eb',b:'#f97316',ok:'#15803d',bad:'#b91c1c',emp:{Gol:'#f97316',LATAM:'#be123c',Azul:'#2563eb'}};
const nf=(v,d=0)=>Number(v).toLocaleString(S.lang==='pt'?'pt-BR':'en-US',{minimumFractionDigits:d,maximumFractionDigits:d});
const MESES={pt:['jan','fev','mar','abr','mai','jun','jul','ago','set','out','nov','dez'],en:['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']};
function eixos(W,H,m,x0,x1,y0,y1,xt,yt,xf,yf){
  const sx=v=>m.l+(v-x0)/(x1-x0)*(W-m.l-m.r),sy=v=>H-m.b-(v-y0)/(y1-y0)*(H-m.t-m.b);let s='';
  yt.forEach(v=>{s+=`<line x1="${m.l}" x2="${W-m.r}" y1="${sy(v)}" y2="${sy(v)}" stroke="${FC.grid}"/><text x="${m.l-8}" y="${sy(v)+4}" text-anchor="end">${yf(v)}</text>`});
  xt.forEach(v=>{s+=`<text x="${sx(v)}" y="${H-m.b+18}" text-anchor="middle">${xf(v)}</text>`});
  s+=`<line x1="${m.l}" x2="${W-m.r}" y1="${H-m.b}" y2="${H-m.b}" stroke="${FC.axis}"/>`;return {sx,sy,s}}
const fsvg=(W,H,body,cap)=>`<figure class="fig"><svg viewBox="0 0 ${W} ${H}" fill="#4b5563" role="img" aria-label="${esc(tr(cap))}">${body}</svg><figcaption>${esc(tr(cap))}</figcaption></figure>`;
const legenda=(items,x,y)=>{let s='',cx=x;items.forEach(([c,n,tipo])=>{s+=tipo==='box'?`<rect x="${cx}" y="${y-9}" width="12" height="12" fill="${c}"/>`:`<line x1="${cx}" x2="${cx+18}" y1="${y-3}" y2="${y-3}" stroke="${c}" stroke-width="3"/>`;s+=`<text x="${cx+(tipo==='box'?17:24)}" y="${y+1}">${esc(n)}</text>`;cx+=(tipo==='box'?17:24)+n.length*7.4+18});return s};
const linha=(pts,c,w=2.5)=>`<polyline fill="none" stroke="${c}" stroke-width="${w}" stroke-linejoin="round" points="${pts.map(p=>p.map(v=>v.toFixed(1)).join(',')).join(' ')}"/>`;
const quart=(a,p)=>{const s=a.slice().sort((x,y)=>x-y),i=(s.length-1)*p,lo=Math.floor(i);return s[lo]+(s[Math.ceil(i)]-s[lo])*(i-lo)};
const viridis=f=>{const st=[[68,1,84],[59,82,139],[33,145,140],[94,201,98],[253,231,37]],i=Math.min(3,Math.floor(f*4)),r=f*4-i;return `rgb(${st[i].map((v,k)=>Math.round(v+(st[i+1][k]-v)*r)).join(',')})`};
const FIG={
 anatomia(){const pt=S.lang==='pt';let s=`<rect x="10" y="10" width="620" height="300" fill="#f8fafc" stroke="#64748b" stroke-width="2" stroke-dasharray="6 4"/><text x="22" y="32" font-weight="700" fill="#475569">fig ${pt?'(a figura: a tela inteira)':'(the figure: the whole canvas)'}</text>`;
  s+=`<rect x="90" y="62" width="470" height="200" fill="#fff" stroke="${FC.ink}" stroke-width="1.5"/><text x="325" y="54" text-anchor="middle" font-weight="700" fill="${FC.ink}">ax.set_title("…")</text>`;
  s+=linha([[100,240],[160,210],[220,220],[290,160],[360,175],[430,120],[550,90]],FC.a,3)+linha([[100,250],[160,235],[220,238],[290,200],[360,215],[430,170],[550,150]],FC.b,3);
  s+=`<rect x="420" y="200" width="128" height="50" fill="#fff" stroke="#cbd5e1"/>`+legenda([[FC.a,'exp.']],430,218)+legenda([[FC.b,'imp.']],430,240)+`<text x="490" y="232" fill="#64748b">ax.legend()</text>`;
  s+=`<text x="325" y="284" text-anchor="middle" fill="${FC.ink}">ax.set_xlabel("…")</text><text x="70" y="162" text-anchor="middle" transform="rotate(-90 70 162)" fill="${FC.ink}">ax.set_ylabel("…")</text>`;
  s+=`<rect x="96" y="68" width="140" height="22" fill="#2563eb"/><text x="104" y="84" fill="#fff" font-weight="700">ax ${pt?'(os eixos)':'(the axes)'}</text><text x="200" y="150" fill="#64748b">ax.plot(x, y)</text>`;
  return fsvg(640,320,s,L('As peças de um gráfico do Matplotlib','The pieces of a Matplotlib chart'))},
 comex(){const W=640,H=330,A=DADOS.anual,e=eixos(W,H,{l:52,r:16,t:34,b:34},1997,2025,0,360,[2000,2005,2010,2015,2020,2025],[0,100,200,300],v=>v,v=>v);
  return fsvg(W,H,e.s+linha(A.map(r=>[e.sx(r[0]),e.sy(r[2])]),FC.b)+linha(A.map(r=>[e.sx(r[0]),e.sy(r[1])]),FC.a)+legenda([[FC.a,tr(L('exportação','exports'))],[FC.b,tr(L('importação','imports'))]],60,18),L('Comércio exterior do Brasil, US$ bilhões por ano (Comex Stat, 1997–2025)','Brazil’s foreign trade, US$ billions per year (Comex Stat, 1997–2025)'))},
 saldo(){const W=640,H=330,A=DADOS.anual,e=eixos(W,H,{l:52,r:16,t:20,b:34},1996.5,2025.5,-20,100,[2000,2005,2010,2015,2020,2025],[-20,0,20,40,60,80,100],v=>v,v=>v);let s=e.s;const bw=(e.sx(1)-e.sx(0))*.72;
  A.forEach(([y,x,m])=>{const v=x-m,y0=e.sy(0),y1=e.sy(v);s+=`<rect x="${e.sx(y)-bw/2}" y="${Math.min(y0,y1)}" width="${bw}" height="${Math.abs(y1-y0)}" fill="${v>=0?FC.ok:FC.bad}"><title>${y}: ${nf(v,1)}</title></rect>`});
  s+=`<line x1="52" x2="${W-16}" y1="${e.sy(0)}" y2="${e.sy(0)}" stroke="${FC.ink}"/>`;
  return fsvg(W,H,s,L('Saldo comercial (exportação menos importação), US$ bilhões','Trade balance (exports minus imports), US$ billions'))},
 dispersao(){const W=640,H=340,A=DADOS.anual,e=eixos(W,H,{l:52,r:20,t:20,b:44},40,300,40,360,[50,100,150,200,250,300],[100,200,300],v=>v,v=>v);let s=e.s;
  A.forEach(([y,x,m])=>{s+=`<circle cx="${e.sx(m)}" cy="${e.sy(x)}" r="6" fill="${viridis((y-1997)/28)}" stroke="#fff"><title>${y}</title></circle>`});
  [A[0],A[A.length-1]].forEach(([y,x,m])=>{s+=`<text x="${e.sx(m)+10}" y="${e.sy(x)+4}" fill="${FC.ink}" font-weight="700">${y}</text>`});
  s+=linha([[e.sx(40),e.sy(40)],[e.sx(300),e.sy(300)]],'#94a3b8',1).replace('/>',' stroke-dasharray="5 4"/>')+`<text x="${e.sx(298)}" y="${e.sy(262)}" fill="#64748b" text-anchor="end">${esc(tr(L('exportação = importação','exports = imports')))}</text>`;
  s+=`<text x="${(52+W-20)/2}" y="${H-6}" text-anchor="middle" fill="${FC.ink}">${esc(tr(L('importação (US$ bi)','imports (US$ bn)')))}</text><text x="14" y="${(20+H-44)/2}" text-anchor="middle" transform="rotate(-90 14 ${(20+H-44)/2})" fill="${FC.ink}">${esc(tr(L('exportação (US$ bi)','exports (US$ bn)')))}</text>`;
  return fsvg(W,H,s,L('Cada ponto é um ano: importação × exportação, cor do roxo (1997) ao amarelo (2025)','Each dot is a year: imports × exports, colour from purple (1997) to yellow (2025)'))},
 hist(){const W=640,H=320,V=DADOS.voos,bins=[];for(let b=6;b<34;b+=2)bins.push(b);const cnt={};let mx=0;
  Object.keys(V).forEach(k=>{cnt[k]=bins.map(b=>V[k].filter(v=>v>=b&&v<b+2).length);mx=Math.max(mx,...cnt[k])});
  const e=eixos(W,H,{l:44,r:16,t:34,b:40},6,34,0,Math.ceil(mx/2)*2,[6,10,14,18,22,26,30,34],[0,2,4,6,8,10].filter(v=>v<=Math.ceil(mx/2)*2),v=>v+'%',v=>v);let s=e.s;
  Object.keys(V).forEach(k=>bins.forEach((b,i)=>{const n=cnt[k][i];if(n)s+=`<rect x="${e.sx(b)+.5}" y="${e.sy(n)}" width="${e.sx(b+2)-e.sx(b)-1}" height="${e.sy(0)-e.sy(n)}" fill="${FC.emp[k]}" fill-opacity=".45" stroke="${FC.emp[k]}"/>`}));
  s+=legenda(Object.keys(V).map(k=>[FC.emp[k],k,'box']),52,18)+`<text x="${(44+W-16)/2}" y="${H-4}" text-anchor="middle" fill="${FC.ink}">${esc(tr(L('taxa de atraso no mês','monthly delay rate')))}</text>`;
  return fsvg(W,H,s,L('Quantos meses caíram em cada faixa de atraso (ANAC, '+DADOS.voosMes.replace('..',' a ')+')','How many months fell in each delay range (ANAC, '+DADOS.voosMes.replace('..',' to ')+')'))},
 box(){const W=640,H=330,V=DADOS.voos,ks=Object.keys(V),e=eixos(W,H,{l:48,r:16,t:20,b:34},0,ks.length,5,35,[],[5,10,15,20,25,30,35],v=>v,v=>v+'%');let s=e.s;
  ks.forEach((k,i)=>{const a=V[k],q1=quart(a,.25),q2=quart(a,.5),q3=quart(a,.75),iq=q3-q1,lo=Math.min(...a.filter(v=>v>=q1-1.5*iq)),hi=Math.max(...a.filter(v=>v<=q3+1.5*iq)),cx=e.sx(i+.5),w=70,c=FC.emp[k];
   s+=`<line x1="${cx}" x2="${cx}" y1="${e.sy(hi)}" y2="${e.sy(q3)}" stroke="${FC.ink}"/><line x1="${cx}" x2="${cx}" y1="${e.sy(q1)}" y2="${e.sy(lo)}" stroke="${FC.ink}"/><line x1="${cx-18}" x2="${cx+18}" y1="${e.sy(hi)}" y2="${e.sy(hi)}" stroke="${FC.ink}"/><line x1="${cx-18}" x2="${cx+18}" y1="${e.sy(lo)}" y2="${e.sy(lo)}" stroke="${FC.ink}"/>`;
   s+=`<rect x="${cx-w/2}" y="${e.sy(q3)}" width="${w}" height="${e.sy(q1)-e.sy(q3)}" fill="${c}" fill-opacity=".35" stroke="${c}" stroke-width="2"/><line x1="${cx-w/2}" x2="${cx+w/2}" y1="${e.sy(q2)}" y2="${e.sy(q2)}" stroke="${FC.ink}" stroke-width="3"/>`;
   a.filter(v=>v<lo||v>hi).forEach(v=>{s+=`<circle cx="${cx}" cy="${e.sy(v)}" r="4" fill="none" stroke="${FC.ink}"/>`});
   s+=`<text x="${cx}" y="${H-12}" text-anchor="middle" fill="${FC.ink}" font-weight="700">${k}</text><text x="${cx+w/2+6}" y="${e.sy(q2)+4}" fill="${FC.ink}">${nf(q2,1)}%</text>`});
  return fsvg(W,H,s,L('Taxa de atraso mensal por empresa: a linha grossa é a mediana','Monthly delay rate by airline: the thick line is the median'))},
 calor(){const W=640,H=180,C=DADOS.calor,ks=Object.keys(C),all=[].concat(...ks.map(k=>C[k])),mn=Math.min(...all),mx=Math.max(...all),l=70,t=12,cw=(W-l-10)/12,ch=40;let s='';
  const cor=v=>{const f=(v-mn)/(mx-mn),a=[254,224,210],b=[165,15,21];return `rgb(${a.map((x,i)=>Math.round(x+(b[i]-x)*f)).join(',')})`};
  ks.forEach((k,r)=>{s+=`<text x="${l-8}" y="${t+r*ch+ch/2+4}" text-anchor="end" fill="${FC.ink}" font-weight="700">${k}</text>`;C[k].forEach((v,m)=>{s+=`<rect x="${l+m*cw}" y="${t+r*ch}" width="${cw-2}" height="${ch-2}" fill="${cor(v)}"/><text x="${l+m*cw+cw/2-1}" y="${t+r*ch+ch/2+4}" text-anchor="middle" fill="${(v-mn)/(mx-mn)>.5?'#fff':FC.ink}">${v}</text>`})});
  MESES[S.lang].forEach((n,m)=>{s+=`<text x="${l+m*cw+cw/2-1}" y="${t+3*ch+16}" text-anchor="middle">${n}</text>`});
  return fsvg(W,H,s,L('Atraso médio (%) por mês do ano: quanto mais escuro, pior','Average delay (%) by month of year: the darker, the worse'))},
 mmovel(){const W=640,H=320,Mn=DADOS.mensal,x=Mn.map(r=>+r[0].slice(0,4)+(+r[0].slice(5,7)-1)/12),y=Mn.map(r=>r[1]),mx=Math.ceil(Math.max(...y)/10)*10;
  const e=eixos(W,H,{l:44,r:16,t:34,b:34},x[0],x[x.length-1],0,mx,[2010,2014,2018,2022,2026],[0,10,20,30,40].filter(v=>v<=mx),v=>v,v=>v);
  const mm=[];for(let i=11;i<y.length;i++)mm.push([e.sx(x[i]),e.sy(y.slice(i-11,i+1).reduce((a,b)=>a+b)/12)]);
  return fsvg(W,H,e.s+linha(x.map((v,i)=>[e.sx(v),e.sy(y[i])]),'#9ca3af',1.2)+linha(mm,'#0a7d4f',3)+legenda([['#9ca3af',tr(L('mensal','monthly'))],['#0a7d4f',tr(L('média móvel 12 meses','12-month moving average'))]],52,18),L('Exportações do Brasil por mês, US$ bilhões (Comex Stat)','Brazil’s monthly exports, US$ billions (Comex Stat)'))},
 saz(){const W=640,H=300,Z=DADOS.saz,e=eixos(W,H,{l:48,r:16,t:16,b:34},0,12,.75,1.15,[],[.8,.9,1,1.1],v=>v,v=>nf(v,1));let s=e.s;const bw=(e.sx(1)-e.sx(0))*.7;
  Z.forEach((v,m)=>{const y0=e.sy(1),y1=e.sy(v);s+=`<rect x="${e.sx(m+.5)-bw/2}" y="${Math.min(y0,y1)}" width="${bw}" height="${Math.abs(y1-y0)}" fill="${v>=1?FC.a:FC.b}"/><text x="${e.sx(m+.5)}" y="${H-12}" text-anchor="middle">${MESES[S.lang][m]}</text><text x="${e.sx(m+.5)}" y="${v>=1?y1-5:y1+14}" text-anchor="middle" font-size="11" fill="${FC.ink}">${nf(v,2)}</text>`});
  s+=`<line x1="48" x2="${W-16}" y1="${e.sy(1)}" y2="${e.sy(1)}" stroke="${FC.ink}"/>`;
  return fsvg(W,H,s,L('Fator sazonal das exportações (2010 em diante): acima de 1, mês mais forte que o normal','Seasonal factor of exports (2010 onwards): above 1, a stronger month than usual'))},
 gini(){const W=640,H=290,e=eixos(W,H,{l:48,r:20,t:20,b:44},0,1,0,.55,[0,.25,.5,.75,1],[0,.1,.2,.3,.4,.5],v=>nf(v,2),v=>nf(v,1));const p=[];for(let i=0;i<=50;i++){const f=i/50;p.push([e.sx(f),e.sy(2*f*(1-f))])}
  let s=e.s+linha(p,'#7c3aed',3);[[0,0,L('puro','pure')],[.5,.5,L('meio a meio','half and half')],[1,0,L('puro','pure')]].forEach(([f,g,n])=>{s+=`<circle cx="${e.sx(f)}" cy="${e.sy(g)}" r="6" fill="#7c3aed"/><text x="${e.sx(f)+(f===1?-10:10)}" y="${e.sy(g)-10}" text-anchor="${f===1?'end':'start'}" fill="${FC.ink}" font-weight="700">${esc(tr(n))} (${nf(g,1)})</text>`});
  s+=`<text x="${(48+W-20)/2}" y="${H-6}" text-anchor="middle" fill="${FC.ink}">${esc(tr(L('proporção de voos atrasados no grupo','share of late flights in the group')))}</text>`;
  return fsvg(W,H,s,L('Índice de Gini para duas classes','Gini index for two classes'))},
 arvore(){const W=640,H=300,pt=S.lang==='pt';const no=(x,y,w,tx,sub,c)=>`<rect x="${x-w/2}" y="${y}" width="${w}" height="${sub?50:36}" rx="8" fill="${c}" stroke="${FC.ink}" stroke-width="1.5"/><text x="${x}" y="${y+(sub?21:23)}" text-anchor="middle" font-weight="700" fill="${FC.ink}">${esc(tx)}</text>${sub?`<text x="${x}" y="${y+40}" text-anchor="middle" fill="#475569">${esc(sub)}</text>`:''}`;
  const ar=(x1,y1,x2,y2,r)=>`<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${FC.ink}" stroke-width="1.5"/><text x="${(x1+x2)/2+(x2<x1?-8:8)}" y="${(y1+y2)/2}" text-anchor="${x2<x1?'end':'start'}" fill="#475569">${r}</text>`;
  const ok='#dcfce7',bad='#fee2e2',q='#e0e7ff';let s='';
  s+=ar(320,46,150,112,pt?'sim':'yes')+ar(320,46,460,112,pt?'não':'no')+ar(460,148,360,222,pt?'sim':'yes')+ar(460,148,560,222,pt?'não':'no');
  s+=no(320,10,300,pt?'atraso na saída ≤ 8 min?':'departure delay ≤ 8 min?','',q)+no(460,112,240,pt?'atraso ≤ 20 min?':'delay ≤ 20 min?','',q);
  s+=no(150,112,190,pt?'no horário':'on time',pt?'3 de 3 voos':'3 of 3 flights',ok)+no(360,222,170,pt?'atrasa':'late',pt?'2 de 3 voos':'2 of 3 flights',bad)+no(560,222,150,pt?'atrasa':'late',pt?'6 de 6 voos':'6 of 6 flights',bad);
  return fsvg(W,H,s,L('A árvore aprendida com 12 voos de exemplo (profundidade máxima 2)','The tree learned from 12 example flights (max depth 2)'))}
};
const cardsOf=l=>l.cards||[l.intro];
function cardAjuda(l,q){const cs=cardsOf(l),pal=s=>new Set(String(s||'').match(/[A-Za-z_][\w.]+/g)||[]),w=pal((q.code||'')+' '+answerText(q)+' '+tr(q.p));let best=cs[0],bs=-1;
  cs.forEach(c=>{if(!c.code)return;const cw=pal(c.code);let n=0;w.forEach(x=>{if(cw.has(x))n++});if(n>bs){bs=n;best=c}});return best}
// Cadastro e progresso na nuvem (Supabase). Vazio = o jogo funciona só com o progresso local.
// A chave aqui é a "anon"/"publishable", feita para ficar no navegador. Nunca use a service_role.
// Nome do jogo e da mascote: troque aqui.
const JOGO={nome:'Coral.py',mascote:'Coral'};
const NUVEM={url:'https://mssudkzjvzbbdnlwnxso.supabase.co',chave:'sb_publishable_PSiSjHw3-xnuczAaKUvrOg_B0oe5wuR',provedores:['google','azure','github']};
const usaNuvem=!!(NUVEM.url&&NUVEM.chave);
// A primeira lição é livre, sem conta; o progresso fica no navegador até a pessoa entrar.
const KV='trilha-python-visitante',KC='trilha-python-convite';
const lsGet=k=>{try{return localStorage.getItem(k)}catch(e){return null}},lsSet=(k,v)=>{try{localStorage.setItem(k,v)}catch(e){}};
let convite=false;
const feitas=()=>ALL.filter(l=>S.done[l.id]).length;
const jaJoga=()=>lsGet(KV)==='1'||feitas()>0;
const podeEntrar=()=>usaNuvem&&!!sb&&!U;
// Convida depois da 2ª lição; se a pessoa disser "agora não", só volta a convidar 5 lições depois.
const hojeConvida=()=>{if(!podeEntrar())return false;const n=feitas(),x=+(lsGet(KC)||0);return n>=2&&(!x||n>=x+5)};
const botoesLogin=()=>(ATIVOS&&ATIVOS.length?ATIVOS:NUVEM.provedores.filter(p=>p==='github')).map(p=>p==='github'?`<button class="btn gh" data-act="entrar" data-v="github">${I.gh}${t('withGh')}</button>`:`<button class="btn alt" data-act="entrar" data-v="${esc(p)}">${p==='google'?I.google+t('withGo'):p==='azure'?I.ms+t('withMs'):esc(p)}</button>`).join('');
const caixaConvite=modal=>{const erro=modal&&(erroDaVolta?textoDoErro(erroDaVolta):foraDoAr||auth==='off'?contaFora():''),tit=erro&&!pedir?t('entrarNaoDeu'):modal&&pedir?t('pedeT'):t('convT');
  const botoes=sb?botoesLogin():auth==='off'?`<button class="btn" data-act="conta-denovo">${t('contaDenovo')}</button>`:`<span class="hint" role="status">${t('loading')}</span>`;
  return `<div class="${modal?'modal':'conv'}" role="dialog"${modal?' aria-modal="true"':''} aria-label="${tit}"><div class="${modal?'mbox':'cbox'}"><div class="fbrow">${snake('','hop')}<h3>${tit}</h3></div>${erro?`<p role="alert">${esc(erro)}</p>`:''}${erro&&!pedir?'':`<p>${t(modal&&pedir?'pedeTx':'convTx')}</p>`}<div class="btns">${botoes}<button class="btn alt" data-act="conv-nao">${t('convNao')}</button></div><p class="small">${t('mesmaConta')}</p><p class="small">${t('priv')} ${t('legal')}</p></div></div>`};
// Se o login volta com erro, o Supabase põe error=... na busca e no # do endereço. Lê e limpa já ao carregar, antes de o
// jogo usar o # como tela. Do endereço só aproveita o código curto, nunca o texto: um link qualquer poderia trazer texto falso.
let erroDaVolta = (() => {
  const busca = new URLSearchParams(location.search), hash = new URLSearchParams(location.hash.slice(1)), le = k => hash.get(k) || busca.get(k);
  if (!le('error') && !le('error_code')) return null;
  history.replaceState(history.state, '', location.pathname + (hash.has('error') || hash.has('error_code') ? '' : location.hash));
  const codigo = [le('error_code'), le('error')].find(c => /^[a-z0-9_]{1,40}$/.test(c || '')) || '';
  return { cancelou: le('error') === 'access_denied' && !/expired|disabled|banned/.test(codigo), codigo };
})();
const voltouComCodigo = /[?&]code=/.test(location.search);
const textoDoErro = e => e.cancelou
  ? tr(L('A entrada foi cancelada antes do fim. Se quiser, tente de novo. O seu progresso continua neste aparelho.', 'Sign-in was cancelled before it finished. You can try again. Your progress is still on this device.'))
  : tr(L('A entrada não foi concluída: o serviço de contas devolveu um erro. Tente de novo ou escolha outra opção. O seu progresso continua neste aparelho.', 'Sign-in did not finish: the account service returned an error. Try again or choose another option. Your progress is still on this device.')) + (e.codigo ? tr(L(` (código: ${e.codigo})`, ` (code: ${e.codigo})`)) : '');
const contaFora = () => tr(L('O serviço de contas não respondeu. Confira a internet e tente de novo em alguns minutos. O seu progresso continua guardado neste aparelho.', 'The account service did not respond. Check your connection and try again in a few minutes. Your progress is still saved on this device.'));
// A primeira lição é livre; o resto pede para entrar. O que foi feito sem conta fica no aparelho e vai junto para a conta.
// No computador de quem desenvolve (localhost) a porta fica aberta, porque o login só funciona no endereço publicado.
const KPED='trilha-python-pedida';
let pedir=false,foraDoAr=false;
const portaAberta=()=>!usaNuvem||!!U||(/^(localhost|127\.0\.0\.1)$/.test(location.hostname)&&!window.PORTA_FECHADA)||(()=>{try{return Object.keys(localStorage).some(k=>/^sb-.*-auth-token$/.test(k))}catch(e){return false}})();
// Devolve true quando a ação pede conta: guarda o que a pessoa queria fazer e abre a janela de entrar.
function porta(acao){if(portaAberta())return false;try{sessionStorage.setItem(KPED,JSON.stringify(acao))}catch(e){}lsSet(KV,'1');R=null;DZ=null;pedir=convite=true;render();focoConvite();return true}
function abrirPedida(){let x=null;try{x=JSON.parse(sessionStorage.getItem(KPED)||'null');sessionStorage.removeItem(KPED)}catch(e){}
  if(!x||R||DZ)return;if('rio' in x){RIO.abrir(x.rio||undefined);return}const b=document.createElement('button');Object.assign(b.dataset,x);b.hidden=true;document.body.appendChild(b);b.click();b.remove()}
const focoConvite=()=>{const b=document.querySelector('.modal .btns .btn');if(b)b.focus({preventScroll:true})};
const KEY='trilha-python-v1';
// Métricas anônimas: nenhum nome, conta, IP guardado ou identificador; nada de cookies.
// Respeitam Do Not Track, Global Privacy Control e o botão no rodapé do mapa.
const KM='trilha-python-metricas',KF='trilha-python-fonte';
const aplicarFonte=()=>document.documentElement.classList.toggle('legivel',lsGet(KF)==='1');aplicarFonte();
// Certificado: desenhado num canvas, no próprio aparelho.
let certAberto=false,lembreteAberto=false;
// Certificado: com a conta, o banco confere as lições salvas e emite um código único com QR,
// que qualquer pessoa confere em yucavalcante.com/code-fauna/validar/. Sem conta, sai o certificado local, sem código.
const CF_CERT=()=>window.CodeFaunaCertificado;
let certEst={st:'',msg:'',cert:null},certProva=false;
const caixaCert=()=>{const logado=!!(sb&&U),e=certEst,c=e.cert;
  const corpo=c?`<p role="status">${t('certPronto')}</p><p class="cert-cod">${esc(c.codigo)}</p><div class="cert-qr">${CF_CERT().qrSvg(c.codigo)}</div><p><a href="${esc(c.url)}" target="_blank" rel="noopener">${t('certValidar')} ↗</a></p><div class="btns"><button class="btn alt" data-act="cert-fechar">${t('certFechar')}</button></div>`
   :`<p>${t('certTx')}</p><p class="cert-prova">${certProva?t('certProva'):''}</p><label class="hint" for="certNome">${t('certNome')}</label><input id="certNome" class="field cert-campo" maxlength="80" autocomplete="name" value="${esc(lsGet('trilha-python-cert-nome')||nomeU()||'')}">${e.msg?`<p class="aviso" role="alert">${esc(e.msg)}</p>`:''}`
   +(logado?`<div class="btns"><button class="btn ok" data-act="cert-baixar" ${e.st==='emitindo'?'disabled':''}>${e.st==='emitindo'?t('certEmitindo'):t('certBaixar')}</button><button class="btn alt" data-act="cert-fechar">${t('certFechar')}</button></div>`
   :`<p class="hint">${t('certEntrar')}</p>${podeEntrar()?`<div class="btns">${botoesLogin()}</div>`:''}<div class="btns"><button class="btn alt" data-act="cert-local">${t('certSemCodigo')}</button><button class="btn alt" data-act="cert-fechar">${t('certFechar')}</button></div><p class="small">${t('certSemCodigoTx')}</p>`);
  return `<div class="modal" role="dialog" aria-modal="true" aria-labelledby="ceT"><div class="mbox"><div class="fbrow">${snake('','hop')}<h3 id="ceT">${t('certT')}</h3></div>${corpo}</div></div>`};
const lerNomeCert=()=>{const f=document.getElementById('certNome'),nome=(f&&f.value||'').trim().replace(/\s+/g,' ').slice(0,80);if(nome.length<2){certEst.msg=t('certNomeCurto');render();const g=document.getElementById('certNome');if(g)g.focus();return null}lsSet('trilha-python-cert-nome',nome);return nome};
async function emitirCert(){if(certEst.st==='emitindo')return;const nome=lerNomeCert();if(!nome)return;const C=CF_CERT();
  if(!C||!sb||!U){certEst.msg=t('certErro');render();return}
  certEst={st:'emitindo',msg:'',cert:null};render();
  // O banco lê o progresso salvo na conta: manda o que falta antes de pedir o certificado.
  clearTimeout(nuvemT);await enviar();
  try{const c=await C.emitir(sb,'py',nome,{mascote:m=>m==='triste'?snake('sad'):snake('',m==='festa'?'hop':''),licoes:()=>{certAberto=false;render();const m=document.querySelector('.trilha,.unit');if(m){m.style.scrollMarginTop='90px';m.scrollIntoView({block:'start'})}}});certEst={st:'ok',msg:'',cert:c};render();confetti();sfx('win');await desenharCert(c.nome,c)}
  catch(err){const m=err&&err.motivo;certEst={st:'',cert:null,msg:m==='curso_incompleto'&&err.minimo?t('certFalta').replace('{m}',err.minimo).replace('{n}',err.minimo-(err.feitos||0)):m==='nome_invalido'?t('certNomeCurto'):err&&err.texto||t('certErro')};render()}}
function baixarCert(){const nome=lerNomeCert();if(nome)desenharCert(nome,null)}
async function desenharCert(nome,cert){
  const W=1600,H=1130,c=document.createElement('canvas');c.width=W;c.height=H;const x=c.getContext('2d');
  x.fillStyle='#140c28';x.fillRect(0,0,W,H);x.strokeStyle='#ffd43b';x.lineWidth=16;x.strokeRect(40,40,W-80,H-80);x.strokeStyle='#4b3680';x.lineWidth=6;x.strokeRect(76,76,W-152,H-152);
  const px=7,linhas=snakeRows('happy');linhas.forEach((r,yy)=>[...r].forEach((ch,xx)=>{if(ch==='.')return;const v=SNK[ch];x.fillStyle=typeof v==='function'?v(xx,yy):v;x.fillRect(W/2-SNAKE_W/2*px+xx*px,140+yy*px,px,px)}));
  x.textAlign='center';const F=(w,sz,f)=>`${w} ${sz}px ${f}`;
  x.fillStyle='#ffd43b';x.font=F('700',40,'Segoe UI,Roboto,Arial,sans-serif');x.fillText('Coral.py',W/2,420);
  x.fillStyle='#b8acd9';x.font=F('600',34,'Segoe UI,Roboto,Arial,sans-serif');x.fillText(t('certL1').toUpperCase(),W/2,490);
  let sz=84;x.font=F('700',sz,'Georgia,serif');while(x.measureText(nome).width>W-260&&sz>36){sz-=4;x.font=F('700',sz,'Georgia,serif')}
  x.fillStyle='#f6f0ff';x.fillText(nome,W/2,620);x.fillStyle='#ffd43b';x.fillRect(W/2-300,650,600,4);
  x.fillStyle='#f6f0ff';x.font=F('400',36,'Segoe UI,Roboto,Arial,sans-serif');x.fillText(t('certL2'),W/2,730);x.fillText(t('certL3'),W/2,782);
  const dt=(cert?new Date(cert.emitido_em):new Date()).toLocaleDateString(S.lang==='en'?'en-GB':'pt-BR',{day:'numeric',month:'long',year:'numeric'});
  x.fillStyle='#b8acd9';x.font=F('400',30,'Segoe UI,Roboto,Arial,sans-serif');const ch=CF_CERT()&&CF_CERT().cargaHoraria&&CF_CERT().cargaHoraria('py');x.fillText(`${t('certData')} ${dt}${ch?' · '+t('certCarga').replace('{n}',ch):''} · ${S.xp} XP`,W/2,cert?850:880);
  if(cert){x.fillStyle='#ffd43b';x.font=F('700',38,'Consolas,Menlo,monospace');x.fillText(`${t('certCodigo')}: ${cert.codigo}`,W/2,920);
    x.fillStyle='#b8acd9';x.font=F('400',26,'Segoe UI,Roboto,Arial,sans-serif');x.fillText(t('certConfira'),W/2,968);
    const svg=CF_CERT()&&CF_CERT().qrSvg(cert.codigo,{celula:8});if(svg){try{const im=new Image();im.src='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(svg);await im.decode();x.fillStyle='#fff';x.fillRect(W-290,H-290,190,190);x.drawImage(im,W-282,H-282,174,174)}catch(e){}}}
  x.fillStyle='#b8acd9';x.font=F('400',26,'Segoe UI,Roboto,Arial,sans-serif');x.fillText('yucavalcante.com/coral-py',W/2,cert?1015:1000);
  c.toBlob(b=>{const a=document.createElement('a');a.href=URL.createObjectURL(b);a.download=cert?`certificado-coral-py-${cert.codigo}.png`:'certificado-coral-py.png';document.body.appendChild(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove()},500)},'image/png')}
const metricasOk=()=>usaNuvem&&!/^(localhost|127.0.0.1)$/.test(location.hostname)&&lsGet(KM)!=='0'&&navigator.doNotTrack!=='1'&&!navigator.globalPrivacyControl;
let filaEv=[],evT=null;
function ev(tipo,o){if(!metricasOk())return;if(/^(licao_inicio|licao_fim|desafio_ok)$/.test(tipo)&&window.CodeFaunaMedicao)window.CodeFaunaMedicao.evento('coral-py',tipo,o&&o.licao);/* contagem de visitas da Code Fauna */filaEv.push(Object.assign({tipo,idioma:S.lang==='en'?'en':'pt'},o||{}));clearTimeout(evT);evT=setTimeout(enviarEv,4000)}
function enviarEv(){if(!filaEv.length)return;const corpo=JSON.stringify(filaEv.splice(0,50));try{fetch(NUVEM.url+'/rest/v1/eventos',{method:'POST',keepalive:true,headers:{apikey:NUVEM.chave,'Content-Type':'application/json',Prefer:'return=minimal'},body:corpo}).catch(()=>{})}catch(e){}}
addEventListener('pagehide',enviarEv);
document.addEventListener('visibilitychange',()=>{if(document.visibilityState==='hidden')enviarEv()});
addEventListener('error',e=>ev('erro',{detalhe:(String(e.message||'erro')+' @'+String(e.filename||'').split('/').pop()+':'+(e.lineno||0)).slice(0,300)}));
addEventListener('unhandledrejection',e=>ev('erro',{detalhe:String(e.reason&&e.reason.message||e.reason).slice(0,300)}));
const novoS=()=>({lang:S?S.lang:'pt',done:{},xp:0,streak:0,last:'',rev:{},desafios:{},meta:1,hoje:{d:'',n:0},prot:0,avancado:{feitas:{}}});
// Só espera o login carregar se houver uma sessão guardada ou se a pessoa está voltando do Google/GitHub.
const temSessao=()=>{try{return /access_token|[?&]code=|error_description/.test(location.href)||Object.keys(localStorage).some(k=>/^sb-.*-auth-token/.test(k))}catch(e){return true}};
let S=null;S=novoS();let DZ=null,R=null,resetArm=false,sb=null,U=null,auth=usaNuvem?(temSessao()?'carregando':'fora'):'off',nuvemT;
const app=document.getElementById('app');
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const t=k=>UI[S.lang][k];
const tr=x=>Array.isArray(x)?x[S.lang==='pt'?0:1]:(P[x]?tr(P[x]):x);
const shuffle=a=>{a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
const dstr=d=>`${d.getFullYear()}-${d.getMonth()+1}-${d.getDate()}`;
const today=()=>dstr(new Date());
const yest=()=>{const d=new Date();d.setDate(d.getDate()-1);return dstr(d)};
// Dia como número, para contar quantos dias a pessoa ficou sem jogar.
const dn=x=>{if(!x)return NaN;const [y,m,d]=x.split('-').map(Number);return Math.round(Date.UTC(y,m-1,d)/864e5)};
const faltou=()=>dn(today())-dn(S.last)-1;
// A sequência continua viva enquanto as proteções cobrem os dias perdidos.
const liveStreak=()=>S.last&&faltou()<=(S.prot||0)?S.streak:0;
const feitasHoje=()=>S.hoje&&S.hoje.d===today()?S.hoje.n:0;
// ---------- o progresso não se perde por causa de outra aba, de outro aparelho ou de outra pessoa ----------
// S.quando: a hora de cada lição e desafio feito. S.zero: quando a pessoa apagou o progresso da conta. S.limpo: quando este
// aparelho foi esvaziado. S.dono: de quem é o progresso guardado aqui.
let gravado=null,falhasEnvio=0,fila=Promise.resolve(false),sairAssim=false;
const obj=x=>x&&typeof x==='object'&&!Array.isArray(x)?x:{};
const gavetas=x=>({d:x.done,z:x.desafios,a:x.avancado.feitas});
// O que vem do aparelho ou da conta pode estar estragado por dentro: cada campo volta ao tipo certo em vez de travar o jogo.
function arrumar(x){const n=novoS(),r=Object.assign({},n,x);Object.entries(n).forEach(([k,p])=>{if(Array.isArray(p))r[k]=Array.isArray(r[k])?r[k]:[];else if(typeof p==='object')r[k]=obj(r[k]);else if(typeof p==='number')r[k]=Number(r[k])||0});
  r.rev=Object.fromEntries(Object.entries(r.rev).filter(([,v])=>v&&typeof v==='object'));r.avancado={feitas:obj(r.avancado.feitas)};if(!UI[r.lang])r.lang=n.lang;return carimbar(r,1)}
function carimbar(x,hora){x.quando=obj(x.quando);Object.entries(gavetas(x)).forEach(([g,o])=>Object.keys(o).forEach(k=>{if(o[k]&&!x.quando[g+k])x.quando[g+k]=hora}));return x}
// O progresso foi apagado em outro aparelho: o que é de antes some junto, o que foi feito depois fica.
function feitasDepois(x,hora){const r=novoS(),de=gavetas(x),para=gavetas(r);r.quando={};Object.keys(de).forEach(g=>Object.keys(de[g]).forEach(k=>{if((x.quando[g+k]||0)>hora){para[g][k]=de[g][k];r.quando[g+k]=x.quando[g+k]}}));return r}
function doAparelho(){const b=localStorage.getItem(KEY);if(!b||b===gravado)return null;gravado=b;try{const x=JSON.parse(b);return x&&typeof x==='object'&&!Array.isArray(x)?arrumar(x):null}catch(e){return null}}
// Duas abas gravam no mesmo lugar: antes de gravar, o que a outra aba escreveu é lido e juntado.
function juntarAparelho(){const d=doAparelho();if(!d)return false;if((d.limpo||0)>(S.limpo||0)){d.lang=S.lang;S=d;return true}if((d.limpo||0)<(S.limpo||0))return false;
  const zero=Math.max(S.zero||0,d.zero||0),dono=S.dono||d.dono;S=juntar(S,d);S.zero=zero;S.dono=dono;return true}
function gravar(){try{juntarAparelho();const x=JSON.stringify(S);localStorage.setItem(KEY,x);gravado=x}catch(e){dispatchEvent(new Event('sem-guardar'))}}
const agendar=ms=>{clearTimeout(nuvemT);nuvemT=setTimeout(enviar,ms)};
const save=()=>{carimbar(S,Date.now());gravar();if(sb&&U)agendar(600)};
// Esvazia o aparelho. Com dono (quem está na conta), marca também a conta, e o vazio vale por cima do que está lá.
function esvaziar(dono){const hora=Math.max(Date.now(),(S.limpo||0)+1);S=novoS();S.limpo=hora;if(dono){S.zero=hora;S.dono=dono}save()}
// Junta o progresso da conta. Só um "apagar" pedido na própria conta, mais novo que o outro lado, vale por cima.
function juntarNuvem(n,dono){
  if(S.dono&&S.dono!==dono)trocarDeDono();
  if(n&&typeof n==='object'){n=arrumar(n);const mesma=S.dono===dono,zn=n.zero||0,zl=S.zero||0,{lang,limpo}=S;
    if(mesma&&zn>zl){S=juntar(n,feitasDepois(S,zn));S.lang=lang;S.limpo=limpo}else S=juntar(S,mesma&&zl>zn?feitasDepois(n,zl):n);
    S.zero=mesma?Math.max(zn,zl):zn}
  S.dono=dono;retomarGuardado(dono);gravar()}
// Aparelho dividido: o progresso de quem saiu sem conseguir subir fica guardado à parte e volta quando essa pessoa entrar de novo.
const lugarDe=dono=>`${KEY}:guardado:${dono}`;
function trocarDeDono(){lsSet(lugarDe(S.dono),JSON.stringify(S));const hora=Math.max(Date.now(),(S.limpo||0)+1);S=novoS();S.limpo=hora}
function retomarGuardado(dono){try{const g=JSON.parse(localStorage.getItem(lugarDe(dono))||'null');if(!g)return;const n=arrumar(g),z=S.zero||0;S=juntar(S,z>(n.zero||0)?feitasDepois(n,z):n);localStorage.removeItem(lugarDe(dono))}catch(e){}}
// Lê a linha da pessoa e junta com o que está no aparelho. Se falhar, nada é gravado.
async function ler(){const quem=U.id;const {data,error}=await sb.from('progresso').select('dados').eq('user_id',quem).maybeSingle();
  if(error||!U||U.id!==quem)return false;juntarNuvem(data&&data.dados,quem);return true}
// Antes de cada gravação a conta é lida de novo: outro aparelho pode ter gravado enquanto este estava aberto. Um envio espera o
// outro terminar. Devolve true só quando a conta confirmou; se falhar, tenta de novo sozinho algumas vezes.
const ate=(ms,tarefa)=>Promise.race([tarefa,new Promise(ok=>setTimeout(ok,ms,false))]);
function enviar(){return fila=fila.then(enviarJa,enviarJa)}
async function lerEGravar(){if(!await ler())return false;const {dono,limpo,...dados}=S;const {error}=await sb.from('progresso').upsert({user_id:U.id,dados,atualizado:new Date().toISOString()});return !error}
async function enviarJa(){nuvemT=null;if(!sb||!U)return false;const ok=await ate(20000,lerEGravar().catch(()=>false));if(!U)return false;
  if(ok){falhasEnvio=0;sairAssim=false}else{if(!falhasEnvio)toast(t('offline'));if(!nuvemT&&falhasEnvio<4)agendar([5,15,45,120][falhasEnvio++]*1000)}return ok}
// Ao trocar de aba ou fechar, o que falta subir sobe logo. Quando a internet volta, também.
const jaVai=()=>{if(nuvemT&&U){clearTimeout(nuvemT);enviar()}};
addEventListener('pagehide',jaVai);document.addEventListener('visibilitychange',()=>{if(document.hidden)jaVai()});addEventListener('online',()=>{if(sb&&U){clearTimeout(nuvemT);falhasEnvio=0;enviar()}});
// Outra aba gravou: o mapa se atualiza, mas uma lição, um desafio ou uma janela aberta não são refeitos.
addEventListener('storage',e=>{if(e.key!==KEY||!e.newValue||!ALL.length)return;try{if(juntarAparelho()&&!R&&!DZ&&!RIO.aberto&&!document.querySelector('.modal')){const y=scrollY;render();scrollTo(0,y)}}catch(er){}});
const dnum=x=>{if(!x)return 0;const [y,m,d]=x.split('-').map(Number);return y*10000+m*100+d};
// Junta o progresso do navegador com o da conta: nada que foi feito em um dos dois se perde.
function juntar(a,b){if(!b||typeof b!=='object')return a;const quando=Object.assign({},b.quando);Object.entries(a.quando||{}).forEach(([k,v])=>{quando[k]=Math.min(v,quando[k]||v)});const done=Object.assign({},b.done||{},a.done||{});const na=dnum(a.last),nb=dnum(b.last);const w=na>nb?a:nb>na?b:((a.streak||0)>=(b.streak||0)?a:b);
  const rev=Object.assign({},b.rev||{});Object.entries(a.rev||{}).forEach(([k,v])=>{if(!rev[k]||v.t>=rev[k].t)rev[k]=v});
  const ha=a.hoje||{},hb=b.hoje||{},hoje=dnum(ha.d)>dnum(hb.d)?ha:dnum(hb.d)>dnum(ha.d)?hb:((ha.n||0)>=(hb.n||0)?ha:hb);
  return {lang:a.lang,done,xp:Math.max(a.xp||0,b.xp||0),streak:w.streak||0,last:w.last||'',rev,desafios:Object.assign({},b.desafios||{},a.desafios||{}),nivelFeito:!!(a.nivelFeito||b.nivelFeito),meta:a.meta||b.meta||1,hoje:{d:hoje.d||'',n:hoje.n||0},prot:w.prot||0,avancado:RIO.juntar(a.avancado,b.avancado),quando,zero:a.zero,limpo:a.limpo,dono:a.dono}}
const carregarLib=()=>new Promise((ok,no)=>{if(window.supabase)return ok();const el=document.createElement('script');el.src='js/vendor/supabase.js';el.onload=ok;el.onerror=no;document.head.appendChild(el)});
async function conectar(){
  try{await carregarLib();sb=window.supabase.createClient(NUVEM.url,NUVEM.chave);
    try{const r=await fetch(NUVEM.url+'/auth/v1/settings',{headers:{apikey:NUVEM.chave}});const j=await r.json();ATIVOS=NUVEM.provedores.filter(p=>j.external&&j.external[p])}catch(e){ATIVOS=null}
    const {data}=await sb.auth.getSession();if(!data.session&&voltouComCodigo&&!erroDaVolta)erroDaVolta={cancelou:false,codigo:''};if(erroDaVolta&&!data.session){convite=true;lsSet(KV,'1');history.replaceState(null,'',location.pathname+(/access_token|error|code=/.test(location.hash)?'':location.hash))}await entrou(data.session);if(erroDaVolta&&!U)focoConvite();
    sb.auth.onAuthStateChange((ev,ses)=>{if(ev==='SIGNED_OUT'){U=null;auth='fora';render()}else if(ses&&(!U||U.id!==ses.user.id))entrou(ses)});
  }catch(e){sb=null;auth='off';render();toast(t('offline'))}
}
async function entrou(ses){
  if(!ses){U=null;auth='fora';render();return}
  U=ses.user;auth='dentro';
  carimbar(S,Date.now());await enviar();
  convite=pedir=false;foraDoAr=false;erroDaVolta=null;render();abrirPedida();
}
// A Microsoft só devolve o e-mail se ele for pedido no escopo (igual ao Silk.web, que usa a mesma conta)
// Antes de sair da página, confere se o serviço de contas responde: se não, a pessoa fica no jogo e lê o motivo.
async function entrar(p){if(!sb)return;const falha=()=>{foraDoAr=true;convite=true;lsSet(KV,'1');render();focoConvite()};
  try{const r=await fetch(NUVEM.url+'/auth/v1/settings',{headers:{apikey:NUVEM.chave},signal:AbortSignal.timeout(8000)});if(!r.ok)throw 0}catch(e){falha();return}
  foraDoAr=false;const {error}=await sb.auth.signInWithOAuth({provider:p,options:Object.assign({redirectTo:location.origin+location.pathname},p==='azure'?{scopes:'email profile'}:{})})||{};if(error)falha()}
// Sair só esvazia o aparelho depois que a conta confirmou a gravação. Sem confirmação em 6 segundos, o jogo explica e oferece
// sair mantendo o progresso aqui.
async function sair(){clearTimeout(nuvemT);const subiu=!sairAssim&&await ate(6000,enviar());
  if(!subiu&&!sairAssim){sairAssim=true;render();toast(t('sairFalha'));const b=document.querySelector('[data-act=sair]');if(b)b.focus();return}
  clearTimeout(nuvemT);sairAssim=false;U=null;auth='fora';if(subiu)esvaziar();
  const r=sb&&await sb.auth.signOut().catch(e=>({error:e}));if(r&&r.error)try{Object.keys(localStorage).filter(k=>/^sb-.*-auth-token/.test(k)).forEach(k=>localStorage.removeItem(k))}catch(e){} // sem internet, a biblioteca guardaria a sessão
  render()}
function baixarDados(){const prov=U&&U.app_metadata&&U.app_metadata.provider;
  const dados={jogo:'Coral.py',exportado:new Date().toISOString(),conta:U?{id:U.id,email:U.email||null,nome:nomeU()||null,provedor:prov||null,criada:U.created_at||null}:null,progresso:S};
  const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([JSON.stringify(dados,null,2)],{type:'application/json'}));a.download='coral-py-meus-dados.json';document.body.appendChild(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove()},500)}
let apagando=false;
// Ação sem volta pede dois cliques separados: duplo clique, toque duplo e tecla segurada contam como um clique só.
let ultimoClique=-1e9;
const separado=e=>{const colado=e.detail>1||e.timeStamp-ultimoClique<600;ultimoClique=e.timeStamp;return !colado};
async function apagarConta(){if(!sb||!U)return;const {error}=await sb.rpc('apagar_minha_conta');if(error){apagando=false;render();toast(t('apagarErro'));return}
  try{[KEY,KV,KC].forEach(k=>localStorage.removeItem(k));Object.keys(localStorage).filter(k=>k.startsWith(KR)).forEach(k=>localStorage.removeItem(k))}catch(e){}
  clearTimeout(nuvemT);await sb.auth.signOut().catch(()=>{});U=null;auth='fora';apagando=false;esvaziar();render();toast(t('apagado'))}
const caixaApagar=()=>`<div class="modal" role="alertdialog" aria-modal="true" aria-labelledby="apT" aria-describedby="apTx"><div class="mbox"><div class="fbrow">${snake('sad')}<h3 id="apT">${t('apagarT')}</h3></div><p id="apTx">${t('apagarTx')}</p><div class="btns"><button class="btn bad" data-act="apagar-sim">${t('apagarSim')}</button><button class="btn alt" data-act="apagar-nao" autofocus>${t('apagarNao')}</button></div></div></div>`;
const nomeU=()=>U?(U.user_metadata&&(U.user_metadata.user_name||U.user_metadata.name))||U.email||'':'';
// Lição atual: a primeira não feita depois da última feita. Assim, uma lição nova acrescentada num mundo que a
// pessoa já passou fica liberada, mas não trava o mundo em que ela está.
const cur=()=>{let ult=-1;ALL.forEach((l,i)=>{if(S.done[l.id])ult=i});const i=ALL.findIndex((l,k)=>k>ult&&!S.done[l.id]);return i!==-1?i:ALL.findIndex(l=>!S.done[l.id])};
const norm=s=>String(s).trim().replace(/\s+/g,' ').replace(/^['"](.*)['"]$/,'$1');
function hl(src){const re=/(#.*$)|(f?"[^"\n]*"|'[^'\n]*')|\b(if|elif|else|for|in|and|or|not|is|True|False|None|while|def|return|import|as|from|try|except|finally|raise|class|self|lambda|with)\b|\b(print|type|len|int|float|str|range|list|dict|sum|max|min|round|abs|sorted|enumerate|zip)\b|\b(\d+(?:\.\d+)?)\b/gm;let out='',i=0;src.replace(re,(m,c,s,k,b,n,off)=>{out+=esc(src.slice(i,off));out+=`<span class="${c?'cm':s?'st':k?'kw':b?'bi':'nu'}">${esc(m)}</span>`;i=off+m.length;return m});return out+esc(src.slice(i))}
const codeBlock=c=>c?`<pre class="code"><code>${hl(c)}</code></pre>`:'';
const optHtml=o=>Array.isArray(o)?`<span>${esc(tr(o))}</span>`:`<code>${esc(o)}</code>`;

function topBar(){const pt=S.lang==='pt';return `<header class="top"><div class="wrap"><a class="voltar" href="/code-fauna/" aria-label="${t('voltarCF')}"><span aria-hidden="true">&lt;</span><span class="vt" aria-hidden="true"> Code Fauna</span></a><a class="brand" href="./">${esc(JOGO.nome)}</a><div class="stat" title="${t('streak')}">${I.flame}${liveStreak()}</div><div class="stat" title="XP">${I.star}${S.xp}</div><button class="icbtn" data-act="som" aria-label="${t('som')}" aria-pressed="${algumSom()}">${algumSom()?I.som:I.mudo}</button><div class="lang" role="group" aria-label="Idioma / Language"><button data-act="lang" data-v="pt" aria-pressed="${pt}">PT</button><button data-act="lang" data-v="en" aria-pressed="${!pt}">EN</button></div>${podeEntrar()?`<button class="link entrar" data-act="convite">${t('entrarCurto')}</button>`:''}${U&&U.user_metadata&&U.user_metadata.avatar_url?`<img class="ava" src="${esc(U.user_metadata.avatar_url)}" alt="${esc(nomeU())}" title="${esc(nomeU())}">`:''}</div></header>`}

function renderMap(){
  const c=cur(),n=ALL.filter(l=>S.done[l.id]).length,OFF=[0,54,82,54,0,-54,-82,-54];
  let h=topBar()+`<section class="hero" aria-labelledby="tituloJogo">${scene()}<div class="wrap"><div><h1 id="tituloJogo">${esc(JOGO.nome)}</h1><p>${t('sub')}</p>${(()=>{const lv=nivel(S.xp),lo=LV[lv],hi=LV[lv+1],pct=hi?(S.xp-lo)/(hi-lo)*100:100;return `<div class="lvl"><b>LV ${lv+1}</b><span>${esc(LVN[S.lang][lv])}</span></div><div class="meter"><i style="width:${pct}%"></i></div><div class="small">${hi?`${S.xp}/${hi} XP · ${t('next')} ${esc(LVN[S.lang][lv+1])}`:`${S.xp} XP`} · ${n}/${ALL.length} ${t('lessons2')}${RIO.contagem()}</div>`})()}${RIO.selo()}${(()=>{const m=S.meta||1,h=feitasHoje(),p=S.prot||0,pt=t('protTx').replace('{n}',p);return `<div class="meta"><div class="metal"><b>${t('metaT')}</b><span>${Math.min(h,m)}/${m}${h>=m?' '+I.check:''}</span>${p?`<span class="prot" role="img" title="${esc(pt)}" aria-label="${esc(pt)}">${I.escudo}${p}</span>`:''}</div><div class="meter"><i style="width:${Math.min(h/m,1)*100}%"></i></div><div class="metab"><button class="lnk" data-act="meta">${t('metaMudar')}</button><button class="lnk" data-act="lembrete">${t('lembrete')}</button></div></div>`})()}${(()=>{const dv=n?devidas().length:0,niv=c!==-1&&ALL[c].ui<NIVEL_MUNDOS&&!S.nivelFeito;return `<div class="acoes">${n===ALL.length?`<button class="btn mini ok" data-act="cert">${t('cert')}</button>`:''}${n?`<button class="btn mini" data-act="treinar">${t('treinar')}${dv?` · ${t('treinarTx').replace('{n}',dv)}`:''}</button>`:''}${niv?`<button class="btn mini alt" data-act="nivel" title="${t('nivelTx')}">${t('nivelBtn')}</button>`:''}${RIO.botaoHero()}</div>`})()}</div>${snake()}</div></section><main>`;
  if(c===-1)h+=`<p class="wrap small tudo">${t('all')}</p>`;
  UNITS.forEach((u,ui)=>{
    h+=`<div class="mundo" style="${CEN.estilo(ui)}"><div class="cena"><div class="wrap"><div class="unit" id="mundo-${ui+1}" style="--u:${u.c};background:${u.c};color:${u.f}"><small>${t('unit')} ${ui+1} · ${I.star} ${u.ls.filter(l=>S.done[l.id]).length}/${u.ls.length}</small><h2>${esc(tr(u.t))}</h2><p>${esc(tr(u.d))}</p>${u.art?`<a class="art" href="${u.art}" target="_blank" rel="noopener">${t('artigo')} ↗</a>`:''}</div></div></div><div class="trilha"><div class="wrap path">`;
    let ant=null;const pos=x=>{const d=ant===null?0:(ant-x)/2;ant=x;return `transform:translateX(${x}px);--dx:${d}px`};
    u.ls.forEach(l=>{const done=S.done[l.id],isCur=l.g===c,lock=!done&&c!==-1&&l.g>c;
      h+=`<div class="stop${isCur?' cur':''}" style="${pos(OFF[l.g%8])}">${isCur?`<span class="marco-anda${OFF[l.g%8]>0?'':' direita'}"><span class="anda-corpo">${snake()}</span></span><span class="bub">${t('start')}</span>`:''}<button class="node${done?' done':''}${lock?' lock':''}" style="--u:${u.c};--uf:${u.f}" data-act="open" data-g="${l.g}" aria-label="${esc(tr(l.t))}${done?', '+t('stDone'):lock?', '+t('stLock'):''}">${done?I.check:lock?I.lock:I.play}</button><span class="lbl">${esc(tr(l.t))}</span></div>`});
    if(u.desafio){const ok=S.desafios[u.desafio.id],lib=u.ls.every(l=>S.done[l.id]);h+=`<div class="stop" style="${pos(0)}"><button class="node trofeu${ok?' done':''}${lib?'':' lock'}" style="--u:#ffd43b;--uf:#2b1a00" data-act="desafio" data-u="${ui}" aria-label="${t('desafio')}: ${esc(tr(u.desafio.titulo))}${ok?', '+t('stDone'):lib?'':', '+t('stLock')}">${ok?I.check:lib?I.trofeu:I.lock}</button><span class="lbl">${t('desafio')}: ${esc(tr(u.desafio.titulo))}</span></div>`}
    const ra=RIO.ramal(ui+1);if(ra)h+=`<div class="stop" style="${pos(0)}"><button class="node ${ra.cls}" style="--u:#2f86b8;--uf:#07040f" ${ra.act} aria-label="${esc(ra.rot)}">${ra.icone}</button><span class="lbl">${esc(ra.tx)}</span></div>`;
    h+='</div></div></div>'});
  h+=RIO.entradaMapa();
  h+=`<div class="wrap"><div class="soon"><div class="node" style="--u:#3776ab;--uf:#fff;width:64px;height:60px">${I.star}</div><div><h3>${t('soon')}</h3><div>${t('soonTx')}</div><div class="mais"><a href="/voos/">${t('lkVoos')}</a><a href="/comercio-exterior-brasileiro/">${t('lkComex')}</a><a href="https://medium.com/@yucavalcante/10-python-tricks-every-data-scientist-learns-too-late-0986f2b51efb" target="_blank" rel="noopener">${t('lkTruques')} ↗</a></div></div></div><div class="foot"><span>${U?`${sairAssim?t('sairFalha'):t('cloud')} (${esc(nomeU())}) · <button class="link" data-act="sair">${sairAssim?t('sairManter'):t('logout')}</button>`:t('saved')+(podeEntrar()?` · <button class="link" data-act="convite">${t('salvarNuvem')}</button>`:'')}</span><button class="link" data-act="reset">${resetArm?t('resetQ'):U?t('resetConta'):t('reset')}</button></div><nav class="foot2" aria-label="${t('creditos')}">${U?`<button class="link" data-act="baixar">${t('baixar')}</button><button class="link" data-act="apagar">${t('apagar')}</button>`:''}${usaNuvem?`<span>${t('metricas')}: ${lsGet(KM)==='0'?t('desligadas'):t('ligadas')} · <button class="link" data-act="metricas">${lsGet(KM)==='0'?t('ligar'):t('desligar')}</button></span>`:''}<span>${tr(L('Sons do jogo','Game sounds'))}: <button class="link" data-act="sons" aria-pressed="${SOM}">${SOM?LIG():DESL()}</button></span><span>${tr(L('Som do bicho','Animal sounds'))}: <button class="link" data-act="som-bicho" aria-pressed="${VOZ.ligada()}">${VOZ.ligada()?LIG():DESL()}</button></span><span>${t('fonte')}: <button class="link" data-act="fonte" aria-pressed="${lsGet(KF)==='1'}">${lsGet(KF)==='1'?t('fonteLeg'):t('fontePix')}</button></span><a href="privacidade.html${S.lang==='en'?'#en':''}">${t('privacidade')}</a><a href="termos.html${S.lang==='en'?'#en':''}">${t('termos')}</a><a href="creditos.html${S.lang==='en'?'#en':''}">${t('creditos')}</a><a href="numeros.html">${t('numeros')}</a><a href="/code-fauna/">Code Fauna</a><a href="https://github.com/YUCAVALCANTE/coral-py">GitHub</a></nav></div></main>`;
  app.innerHTML=h;
  // a cobra rasteja da lição em que a pessoa estava até a de agora
  const cobra=app.querySelector('.marco-anda');
  andarNoMapa(cobra,[...app.querySelectorAll('.stop:has(>[data-act=open])')].map(el=>({id:el.querySelector('[data-g]').dataset.g,el})),String(c),{olha:cobra&&cobra.classList.contains('direita')?-1:1});
}

// Revisão espaçada (caixas de Leitner): cada acerto empurra a pergunta para mais longe; um erro a traz de volta.
const INTERV=[0,1,3,7,16,35],NIVEL_MUNDOS=8;
const diaN=()=>Math.floor((Date.now()-new Date().getTimezoneOffset()*6e4)/864e5);
function registrar(q,ok){if(!q||!q.id)return;const r=S.rev[q.id]||{b:0,t:0,e:0};if(ok)r.b=Math.min(r.b+1,INTERV.length-1);else{r.b=0;r.e=(r.e||0)+1}r.t=diaN();S.rev[q.id]=r}
const vistas=()=>ALL.filter(l=>S.done[l.id]).flatMap(l=>l.qs);
const devidas=()=>{const h=diaN();return vistas().filter(q=>S.rev[q.id]&&h-S.rev[q.id].t>=INTERV[S.rev[q.id].b])};
function marcarDia(){const d=today();let msg='';
  if(S.last!==d){const f=S.last?faltou():Infinity;S.prot=S.prot||0;
    if(f===0)S.streak++;else if(f<=S.prot){S.prot-=f;S.streak++;msg=t('protUsou')}else S.streak=1;
    S.last=d;if(S.streak%7===0&&S.prot<2){S.prot++;msg=msg||t('protGanhou')}}
  if(!S.hoje||S.hoje.d!==d)S.hoje={d,n:0};S.hoje.n++;if(S.hoje.n===(S.meta||1))msg=msg||t('metaOk');
  if(msg)setTimeout(()=>toast(msg),400)}
function iniciar(l,modo){R={l,modo,q:l.qs.map(q=>({q})),total:l.qs.length,n:0,hearts:modo==='nivel'?Infinity:3,wrong:0,res:{}};prep();render();window.scrollTo(0,0)}
function startTreino(){const dv=devidas().sort((a,b)=>S.rev[a.id].b-S.rev[b.id].b||S.rev[a.id].t-S.rev[b.id].t);let qs=dv.slice(0,10);
  if(qs.length<6)qs=qs.concat(shuffle(vistas().filter(q=>!qs.includes(q))).slice(0,6-qs.length));
  if(qs.length)iniciar({id:'__treino',t:L('Treino','Practice'),cards:[],qs:shuffle(qs)},'treino')}
function startNivel(){const qs=[];UNITS.slice(0,NIVEL_MUNDOS).forEach(u=>qs.push(...shuffle(u.ls.flatMap(l=>l.qs).filter(q=>q.k==='mc'||q.k==='tx')).slice(0,2)));
  iniciar({id:'__nivel',t:L('Teste de nivelamento','Placement test'),cards:[],qs},'nivel')}
const repetir=()=>R.modo==='treino'?startTreino():R.modo==='nivel'?startNivel():startLesson(R.l.g);
// A mesma regra do mapa: só abre o que já foi feito ou o que vem até a lição atual.
const trancada=g=>{const c=cur();return c!==-1&&g>c&&!S.done[ALL[g].id]};
// Fim de lição: vai direto para a seguinte, com o nome dela (e o do mundo, quando muda). Na última do curso, no treino e no nivelamento, só o Continuar.
function botoesFim(){const l=R.modo==='licao'&&ALL[R.l.g+1];
  if(!l||trancada(l.g))return `<div class="btns"><button class="btn" data-act="home">${t('cont')}</button></div>`;
  return `<p>${l.ui!==R.l.ui?`${t('unit')} ${l.ui+1} · ${esc(tr(l.u.t))}: `:''}<b>${esc(tr(l.t))}</b></p><div class="btns"><button class="btn" data-act="open" data-g="${l.g}">${t('proxima')}</button><button class="btn alt" data-act="home">${t('aoMapa')}</button></div>`}
function startLesson(g){const l=ALL[g];ev('licao_inicio',{licao:l.id});R={modo:'licao',l,q:cardsOf(l).map((_,c)=>({intro:1,c})).concat(l.qs.map(q=>({q}))),total:l.qs.length+cardsOf(l).length,n:0,hearts:3,wrong:0};prep();render();window.scrollTo(0,0)}
function prep(){const it=R.q[0];Object.assign(R,{sel:null,txt:'',built:[],phase:'ask',ok:null,help:null,code:it&&it.q&&it.q.k==='py'?((R.pyCod||{})[it.q.id]||it.q.ini):'',pyOut:'',pyOk:false,running:false,pyMsg:'',py:''});if(it&&it.q){if(it.q.k==='mc')R.ord=shuffle(it.q.opts.map((_,i)=>i));if(it.q.k==='bd')R.bank=shuffle(it.q.ans.concat(it.q.extra));if(it.q.k==='gap')R.bank=shuffle(it.q.gaps.concat(it.q.extra))}}
function canCheck(){const q=R.q[0].q;if(!q)return true;return q.k==='py'?R.code.trim()!==''&&!R.running:q.k==='mc'?R.sel!==null:q.k==='tx'?R.txt.trim()!=='':q.k==='gap'?R.built.length===q.gaps.length:R.built.length>0}
function answerText(q){return q.k==='py'?q.sol:q.k==='mc'?(Array.isArray(q.opts[q.a])?tr(q.opts[q.a]):q.opts[q.a]):q.k==='tx'?q.ans:q.k==='gap'?q.gaps.join(' · '):q.ans.join(' ')}
function check(){const q=R.q[0].q;let ok;if(q.k==='py')ok=R.pyOk;else if(q.k==='mc')ok=R.sel===q.a;else if(q.k==='tx')ok=norm(R.txt)===norm(q.ans);else if(q.k==='gap')ok=R.built.map(i=>R.bank[i]).join('\u0001')===q.gaps.join('\u0001');else ok=R.built.map(i=>R.bank[i]).join(' ')===q.ans.join(' ');R.phase='fb';R.ok=ok;R.praise=t('right')[Math.floor(Math.random()*4)];
  registrar(q,ok);R.vistas=R.vistas||{};const prim=!R.vistas[q.id];R.vistas[q.id]=1;
  // detalhe = modo:1ª tentativa (1) ou repetição (0): o painel calcula o acerto de primeira por mundo
  ev('resposta',{exercicio:q.id,acertou:ok,detalhe:R.modo+':'+(prim?1:0)});if(R.modo==='nivel')(R.res[QM[q.id]]=R.res[QM[q.id]]||[]).push(ok);
  if(!ok){R.wrong++;if(R.modo!=='nivel'){R.hearts--;R.help='ask'}}sfx(ok?'ok':'bad');render()}
function next(){const it=R.q[0];
  if(it.intro||R.ok||R.modo==='nivel'){R.q.shift();R.n++}else if(R.hearts<=0){R.recarga=true;sfx('over');render();return}else R.q.push(R.q.shift());
  if(!R.q.length){finish();return}prep();render();window.scrollTo(0,0)}
function finish(){const lv0=nivel(S.xp),nq=R.l.qs.length;let gain,pulou=null,jornada=false;
  if(R.modo==='nivel'){let k=0;while(k<NIVEL_MUNDOS&&(R.res[k]||[]).length&&R.res[k].every(Boolean))k++;UNITS.slice(0,k).forEach(u=>u.ls.forEach(l=>{S.done[l.id]=true}));S.nivelFeito=true;pulou=k;gain=0;ev('nivel',{detalhe:String(k)})}
  else if(R.modo==='treino'){gain=R.wrong?3:5;ev('treino',{acertou:!R.wrong})}
  else{const first=!S.done[R.l.id];gain=first?10+(R.wrong?0:5):5;S.done[R.l.id]=true;ev('licao_fim',{licao:R.l.id,acertou:!R.wrong});jornada=first&&ALL.every(l=>S.done[l.id])}
  S.xp+=gain;marcarDia();save();
  const lv1=nivel(S.xp);R.end={gain,pulou,acc:Math.round(100*(R.modo==='nivel'?nq-R.wrong:nq)/(R.modo==='nivel'?nq:nq+R.wrong)),up:lv1>lv0?lv1:null,jornada,conv:hojeConvida()};render();const b=app.querySelector('.btns .btn');if(b)b.focus({preventScroll:true});confetti();sfx(R.end.up!==null?'up':'win');const fim=R.end;setTimeout(()=>{if(R&&R.end===fim)VOZ.falar()},2200)}
function recarregar(){R.recarga=false;R.hearts=3;R.q.push(R.q.shift());prep();render();window.scrollTo(0,0)}
function confetti(){if(matchMedia('(prefers-reduced-motion: reduce)').matches)return;const c=document.createElement('div');c.className='conf';const cols=['#4aa3ff','#ffd43b','#ff4d6d','#5ee06a','#b06cff'];
  c.innerHTML=Array.from({length:36},(_,i)=>`<i style="left:${Math.random()*100}%;background:${cols[i%5]};animation-delay:${Math.random()*.6}s;animation-duration:${1.6+Math.random()}s"></i>`).join('');document.body.appendChild(c);setTimeout(()=>c.remove(),3200)}

function userAns(q){return q.k==='mc'?(Array.isArray(q.opts[R.sel])?tr(q.opts[R.sel]):q.opts[R.sel]):q.k==='tx'?R.txt:R.built.map(i=>R.bank[i]).join(q.k==='gap'?' · ':' ')}
function ajuda(){const q=R.q[0].q;
  if(R.help==='ask')return `<div class="pop" role="dialog" aria-label="${t('helpT')}"><div class="popin fbrow">${snake('','hop')}<div><p class="bubble">${t('helpQ')}</p><div class="row2"><button class="btn" data-act="ajuda-sim">${t('helpYes')}</button><button class="btn alt" data-act="ajuda-nao">${t('helpNo')}</button></div></div></div></div>`;
  const x=cardAjuda(QL[q.id]||R.l,q);return `<div class="modal" role="dialog" aria-modal="true" aria-label="${t('helpT')}"><div class="mbox"><div class="fbrow">${snake()}<h3>${t('helpT')}</h3></div><p>${t('youSaid')} <code>${esc(userAns(q))}</code></p><p>${t('right2')} <code>${esc(answerText(q))}</code></p><p>${t('why')} ${esc(tr(q.ex))}</p><p class="hint">${t('recap')}</p><div class="say">${esc(tr(x.tx))}</div>${codeBlock(x.code)}<button class="btn" data-act="ajuda-nao">${t('got')}</button></div></div>`}
// O cenário do mundo na lição. No celular fica no fluxo da página, depois do texto. Numa tela larga ocupa o fundo todo
// e a lição vira a tela do console, com fundo próprio, para o texto nunca ficar em cima do desenho.
const mundoAtual=()=>{const q=R.q[0]&&R.q[0].q,l=(q&&QL[q.id])||R.l;return l&&l.ui!==undefined?l.ui:0};
const cenario=(ui,bicho='')=>`<div class="cenario" style="${CEN.estilo(ui)}" aria-hidden="true">${bicho}</div>`;
// A barra é fixa: a página reserva a altura dela. Na resposta ela cresce e pode cobrir o cenário, nunca o texto.
function ajustarBarra(){const b=document.querySelector('.lesson>.bar'),c=document.querySelector('.lesson>.cenario');if(!b||!c)return;
  const h=b.offsetHeight;if(R&&R.phase!=='fb')R.barra=h;const base=(R&&R.barra)||h,fixo=getComputedStyle(c).position==='fixed';c.style.setProperty('--barra',base+'px');b.parentElement.style.paddingBottom=(fixo?h+24:Math.max(base,h-c.offsetHeight))+'px'}
addEventListener('resize',ajustarBarra);
// Fim da jornada: a cobra, o que a pessoa fez e o caminho até o certificado. Aparece uma vez, na última lição que faltava.
function fimDaJornada(){const d=UNITS.filter(u=>u.desafio),feitos=d.filter(u=>S.desafios[u.desafio.id]).length,lv=nivel(S.xp),tile=(v,r)=>`<div class="tile"><b>${v}</b><span>${r}</span></div>`;
  return `<div class="lesson" role="main"><h1 class="vh">${esc(JOGO.nome)}</h1><div class="wrap center jornada"><p class="kicker">${I.trofeu}${tr(L('Fim da jornada','End of the journey'))}</p>${snake('','hop')}<h2>${tr(L('Você aprendeu Python!','You learned Python!'))}</h2><p>${tr(L(`Do primeiro print à árvore de decisão: ${UNITS.length} mundos e ${ALL.length} lições, uma de cada vez.`,`From the first print to the decision tree: ${UNITS.length} worlds and ${ALL.length} lessons, one at a time.`))}</p><div class="lvup"><b>LV ${lv+1} · ${esc(LVN[S.lang][lv])}</b></div><div class="tiles">${tile(`${ALL.length}/${ALL.length}`,tr(L('lições','lessons')))}${tile(`${feitos}/${d.length}`,tr(L('desafios','challenges')))}${tile(I.star+S.xp,'XP')}</div><div class="btns"><button class="btn" data-act="cert">${tr(L('Fazer o meu certificado','Get my certificate'))}</button><button class="btn alt" data-act="home">${t('aoMapa')}</button></div><p class="small">${feitos<d.length?tr(L(`No mapa ainda ${d.length-feitos===1?'falta 1 desafio':`faltam ${d.length-feitos} desafios`}, e a Trilha do rio leva o Python para casos maiores.`,`The map still has ${d.length-feitos===1?'1 challenge':`${d.length-feitos} challenges`} to go, and the River trail takes Python to bigger cases.`)):tr(L('Quer ir além? A Trilha do rio, no mapa, leva o Python para casos maiores.','Want to go further? The River trail, on the map, takes Python to bigger cases.'))}</p></div>${cenario(R.l.ui)}</div>`}
function renderLesson(){
  const head=`<h1 class="vh">${esc(JOGO.nome)}${R.l&&R.l.t?' · '+esc(tr(R.l.t)):''}</h1><div class="wrap lhead"><button class="xbtn" data-act="quit" aria-label="${t('quit')}">${I.x}</button><div class="track"><i style="width:${R.n/R.total*100}%"></i></div>${R.modo==='nivel'?'':`<div class="hearts" role="img" aria-label="${R.hearts}/3">${[0,1,2].map(i=>i<R.hearts?I.heart:I.heart0).join('')}</div>`}</div>`;
  if(R.end&&R.end.jornada){app.innerHTML=fimDaJornada();return}
  if(R.end){app.innerHTML=`<div class="lesson" role="main"><h1 class="vh">${esc(JOGO.nome)}</h1><div class="wrap center">${snake('','hop')}<h2>${R.modo==='treino'?t('treinoFim'):R.modo==='nivel'?(R.end.pulou?t('nivelFim').replace('{n}',R.end.pulou):t('nivelZero')):t('done')}</h2>${R.end.up!==null?`<div class="lvup"><span class="blink">LEVEL UP!</span><b>LV ${R.end.up+1} · ${esc(LVN[S.lang][R.end.up])}</b></div>`:''}<p>${R.modo==='treino'?t('treinoTx'):R.modo==='nivel'?'':t('doneTx')}</p><div class="tiles"><div class="tile"><b>${I.star}+${R.end.gain}</b><span>${t('xp')}</span></div><div class="tile"><b>${R.end.acc}%</b><span>${t('acc')}</span></div><div class="tile"><b>${I.flame}${liveStreak()}</b><span>${t('streak')}</span></div></div>${botoesFim()}${R.end.conv?caixaConvite(false):''}</div>${cenario(R.modo==='licao'?R.l.ui:R.mundo||0)}</div>`;return}
  if(R.recarga){const q=R.q[0].q,x=cardAjuda(QL[q.id]||R.l,q);app.innerHTML=`<div class="lesson" role="main">${head}<div class="wrap center">${snake('sad','shake')}<h2>${t('fail')}</h2><p>${t('recargaTx')}</p><div class="say">${esc(tr(x.tx))}</div>${codeBlock(x.code)}<div class="btns"><button class="btn" data-act="recarregar" autofocus>${t('recargaBtn')}</button><button class="btn alt" data-act="home">${t('back')}</button></div></div>${cenario(mundoAtual())}</div>`;return}
  if(R.fail){app.innerHTML=`<div class="lesson" role="main">${head}<div class="wrap center"><div class="go">GAME<br>OVER</div>${snake('sad','shake')}<h2>${t('fail')}</h2><p>${t('failTx')}</p><p class="blink">${t('cont2')}</p><div class="btns"><button class="btn" data-act="retry">${t('retry')}</button><button class="btn alt" data-act="home">${t('back')}</button></div></div>${cenario(mundoAtual())}</div>`;return}
  const it=R.q[0];R.mundo=mundoAtual();let body='',main='',bar='';
  if(it.intro){const cs=cardsOf(R.l),x=cs[it.c];body=`<span class="kicker">${I.star}${t('newIdea')}${cs.length>1?` · ${it.c+1}/${cs.length}`:''}</span><h2>${esc(tr(R.l.t))}</h2>${x.h?`<h3 class="ch">${esc(tr(x.h))}</h3>`:''}<div class="intro">${snake()}<div class="say">${esc(tr(x.tx))}</div></div>${codeBlock(x.code)}${x.fig?FIG[x.fig]():''}`;main=`<button class="btn" data-act="main">${t('got')}</button>`}
  else{const q=it.q,fb=R.phase==='fb';body=`${R.modo!=='licao'&&QL[q.id]?`<span class="kicker">${esc(tr(R.l.t))} · ${esc(tr(QL[q.id].t))}</span>`:''}<h2>${esc(tr(q.p))}</h2>${q.k==='gap'?'':codeBlock(q.code)}`;
    if(q.k==='gap'){const ps=q.code.split('___');body+=`<pre class="code"><code>${ps.map((pt,i)=>hl(pt)+(i<ps.length-1?(R.built[i]!==undefined?`<button class="slot cheio" data-act="unb" data-i="${i}" ${fb?'disabled':''}>${esc(R.bank[R.built[i]])}</button>`:`<span class="slot">___</span>`):'')).join('')}</code></pre><p class="hint">${t('gapTap')}</p><div class="bank">${R.bank.map((tk,i)=>{const used=R.built.includes(i);return `<button class="chip${used?' used':''}" data-act="bank" data-i="${i}" ${used||fb?'disabled':''}>${esc(tk)}</button>`}).join('')}</div>`}
    if(q.k==='mc')body+=`<div class="opts">${R.ord.map((oi,n)=>{let cls='';if(fb){if(oi===q.a)cls=' right';else if(oi===R.sel)cls=' wrong'}else if(oi===R.sel)cls=' sel';return `<button class="opt${cls}" data-act="opt" data-i="${oi}" ${fb?'disabled':''}><span class="k">${n+1}</span>${optHtml(q.opts[oi])}</button>`}).join('')}</div>`;
    if(q.k==='py')body+=`<label class="hint" for="pyl">${t('pyDica')}</label><textarea id="pyl" class="editor" spellcheck="false" autocapitalize="off" autocomplete="off" rows="${Math.max(6,R.code.split('\n').length+2)}" ${fb||R.running?'disabled':''}>${esc(R.code)}</textarea><div class="btns esq"><button class="btn alt" data-act="py-rodar" ${fb||R.running?'disabled':''}>${t('rodar')}</button></div>${R.pyMsg&&!R.py?`<p class="aviso" role="status">${esc(R.pyMsg)}</p>`:''}${pyAviso(R)}<h3 class="ch">${t('saidaT')}</h3><pre class="code saida" aria-live="polite">${esc(R.pyOut)}</pre>${erroHtml(R.pyOut)}${fb&&!R.ok?`<h3 class="ch">${t('esperado')}</h3><pre class="code saida">${esc(q.out)}</pre>`:''}`;
    if(q.k==='tx')body+=`<input class="field" id="ans" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="${String(q.ans).includes('\n')?t('typeLinhas'):t('typeHere')}" value="${esc(R.txt)}" ${fb?'disabled':''}>${String(q.ans).includes('\n')?`<p class="small">${t('typeLinhasTx')}</p>`:''}`;
    if(q.k==='bd')body+=`<p class="hint">${t('tap')}</p><div class="line">${R.built.map((bi,n)=>`<button class="chip" data-act="unb" data-i="${n}" ${fb?'disabled':''}>${esc(R.bank[bi])}</button>`).join('')}</div><div class="bank">${R.bank.map((tk,i)=>{const used=R.built.includes(i);return `<button class="chip${used?' used':''}" data-act="bank" data-i="${i}" ${used||fb?'disabled':''}>${esc(tk)}</button>`}).join('')}</div>`;
    if(fb){bar=R.ok?' ok':' bad';main=`<div class="fb fbrow">${snake(R.ok?'':'sad',R.ok?'hop':'shake')}<div><h3>${R.ok?I.check+R.praise:t('wrong')}</h3>${R.ok?'':q.k==='py'?(()=>{const n=(R.pyTent||{})[q.id]||0;return n>=3?`<p>${t('ans')}</p>${codeBlock(q.sol)}`:dicaHtml(q.sol,q.ini,n)+`<p>${t('pyDeNovo')}</p>`})():`<p>${t('ans')} <code>${esc(answerText(q))}</code></p>`}<p>${esc(tr(q.ex))}</p></div></div><button class="btn${R.ok?' ok':' bad'}" data-act="main">${t('cont')}</button>`}
    else main=`<button class="btn" data-act="main" id="go" ${canCheck()?'':'disabled'}>${t('check')}</button>`}
  app.innerHTML=`<div class="lesson" role="main">${head}<div class="wrap lbody">${body}</div>${cenario(R.mundo,it.intro||R.phase==='fb'?'':snake())}<div class="bar${bar}"><div class="wrap">${main}</div></div>${R.help&&R.q[0].q?ajuda():''}</div>`;
  ajustarBarra();
  // a cobra dá um oi para quem fica parado na lição
  gestoDeEspera(app.querySelector('.cenario .sn')||app.querySelector('.intro .sn'),tr(L('Oi!','Hi!')));
  const f=document.getElementById('ans');if(f&&!f.disabled)f.focus();const hb=document.querySelector('.pop .btn,.mbox .btn');if(hb)hb.focus();
}
function renderBoasVindas(){
  const pt=S.lang==='pt',lang=`<div class="lang" role="group" aria-label="Idioma / Language"><button data-act="lang" data-v="pt" aria-pressed="${pt}">PT</button><button data-act="lang" data-v="en" aria-pressed="${!pt}">EN</button></div>`;
  const head=`<header class="top"><div class="wrap"><a class="voltar" href="/code-fauna/" aria-label="${t('voltarCF')}"><span aria-hidden="true">&lt;</span><span class="vt" aria-hidden="true"> Code Fauna</span></a><a class="brand" href="./">${esc(JOGO.nome)}</a>${lang}</div></header>`;
  if(auth==='carregando'){app.innerHTML=head+`<main class="wrap center">${snake()}<p>${t('loading')}</p></main>`;return}
  app.innerHTML=head+`<main><section class="hero">${scene()}<div class="wrap center">${snake()}<h1>${esc(JOGO.nome)}</h1><p class="blink">PRESS START</p></div></section><div class="wrap center"><h2>${t('welT')}</h2><p>${t('welTx')}</p><div class="pills">${UNITS.map(u=>`<span style="background:${u.c};color:${u.f}">${esc(tr(u.t))}</span>`).join('')}</div><p class="small">${UNITS.length} ${t('units')} · ${ALL.length} ${t('lessons2')}</p><div class="btns"><button class="btn" data-act="visitante" autofocus>${I.play}${t('semConta')}</button><button class="btn alt" data-act="nivel" title="${t('nivelTx')}">${t('nivelBtn')}</button></div>${sb?`<p class="small">${t('ouConta')}</p><div class="btns">${botoesLogin()}</div><p class="small">${t('priv')} ${t('legal')}</p>`:''}</div></main>`;
}
// Desafios: Python de verdade (Pyodide) roda num worker, para um laço infinito não travar a página.
let PW=null,pwSeq=0,pyPronto=false;const pwEsp={};
const PY_LENTO=20000; // depois disso, a tela avisa que o download está demorando
function pyDesliga(){if(PW){PW.terminate();PW=null}pyPronto=false}
// O Python caiu (ou a pessoa pediu para tentar de novo): quem espera recebe a falha, e o próximo pedido baixa do começo.
function pyCai(){pyDesliga();Object.values(pwEsp).forEach(f=>f({fase:'falha'}))}
// A pessoa saiu da tela com o código ainda rodando: ele para ali, para não prender o próximo.
function pyLarga(){Object.values(pwEsp).forEach(f=>f({fase:'largou'}))}
function pyWorker(){if(!PW){PW=new Worker('js/python-worker.js');PW.onmessage=e=>{const f=pwEsp[e.data.id];if(f)f(e.data)};PW.onerror=e=>{e.preventDefault();pyCai()}}return PW}
// Devolve {ok,out} quando o código rodou, ou {semPython:true} quando o Python não chegou a abrir.
function rodarPy(code,lento){return new Promise(fim=>{const id=++pwSeq,aviso=setTimeout(lento,PY_LENTO);
  const acaba=(r,mata)=>{clearTimeout(tm);clearTimeout(aviso);delete pwEsp[id];if(mata)pyDesliga();fim(r);if(mata===2)Object.values(pwEsp).forEach(f=>f({fase:'de-novo'}))};
  let rodou=false,tm=setTimeout(()=>acaba({semPython:true},true),180000);
  pwEsp[id]=d=>{if(d.fase==='rodando'){rodou=pyPronto=true;clearTimeout(aviso);clearTimeout(tm);tm=setTimeout(()=>acaba({ok:false,out:t('tempo')},2),10000)}else if(d.fase==='de-novo')pyWorker().postMessage({id,code});else if(d.fase==='largou'){if(rodou)acaba({ok:false,out:''},2)}else if(d.fase==='falha')acaba({semPython:true},true);else acaba(d)};
  pyWorker().postMessage({id,code})})}
// O aviso vale para o desafio (DZ) e para o mini desafio da lição (R): py é '', 'lento' ou 'falha'.
const pyAviso=o=>o.py?`<div class="pyaviso" role="${o.py==='falha'?'alert':'status'}"><p class="aviso">${t(o.py==='falha'?'pyFalha':'pyLento')}</p><button class="btn" data-act="py-denovo">${t('retry')}</button></div>`:'';
function pyMostra(o,py){o.py=py;render();const a=app.querySelector('.pyaviso');if(a)a.scrollIntoView({block:'nearest'})}
const pyLento=o=>()=>{if((DZ||R)===o&&o.running)pyMostra(o,'lento')};
function pyDeNovo(){const o=DZ||R;if(!o)return;if(o.running){o.renovar=true;pyCai()}else o===DZ?acaoRodar(o.pyConf):rodarLicao(o.pyConf)}
// Trata a falha de download. Devolve true se era uma: nada conta como erro, nem gasta coração.
function pyFalhou(o,r,denovo){if(!r.semPython)return false;if(o.renovar){o.renovar=false;denovo(o.pyConf)}else pyMostra(o,'falha');return true}
const normSaida=s=>String(s).replace(/\r/g,'').trim().split('\n').map(l=>l.trimEnd()).join('\n');
const KR='trilha-python-rascunho-';
function abrirDesafio(ui){const d=UNITS[ui].desafio;DZ={u:ui,d,code:lsGet(KR+d.id)||d.inicial,out:'',msg:'',status:'',tries:0,sol:false,running:false};render();window.scrollTo(0,0)}
async function acaoRodar(conferir){if(DZ.running)return;const el=document.getElementById('cod');if(el)DZ.code=el.value;
  const eu=DZ;DZ.running=true;DZ.py='';DZ.pyConf=conferir;DZ.status='';DZ.msg=pyPronto?t('rodando'):t('carregandoPy');DZ.out='';render();
  const r=await trabalhando(rodarPy(DZ.code,pyLento(eu)),'.desafio .intro .sn');if(DZ!==eu)return;DZ.running=false;DZ.msg='';DZ.py='';if(pyFalhou(eu,r,acaoRodar))return;DZ.out=r.out.replace(/\n$/,'');
  if(conferir){const ok=r.ok&&normSaida(r.out)===normSaida(DZ.d.saida);DZ.status=ok?'ok':'quase';
    if(ok){ev('desafio_ok',{licao:DZ.d.id});if(!S.desafios[DZ.d.id]){S.desafios[DZ.d.id]=true;S.xp+=10;marcarDia();save()}confetti();sfx('win')}else{DZ.tries++;DZ.msg=t('desafioQuase');sfx('bad')}}
  render();const b=document.querySelector(conferir?'[data-act=conferir]':'[data-act=rodar]');if(b)b.focus()}
function renderDesafio(){const d=DZ.d,u=UNITS[DZ.u];
  app.innerHTML=`<div class="lesson" role="main"><h1 class="vh">${esc(JOGO.nome)} · ${t('desafio')}</h1><div class="wrap lhead"><button class="xbtn" data-act="fecha-desafio" aria-label="${t('quit')}">${I.x}</button><span class="kicker">${I.trofeu}${t('desafio')} · ${esc(tr(u.t))}</span></div><div class="wrap lbody desafio"><h2>${esc(tr(d.titulo))}</h2><div class="intro">${snake()}<div class="say">${esc(tr(d.enunciado))}</div></div><label class="hint" for="cod">${t('editorDica')}</label><textarea id="cod" class="editor" spellcheck="false" autocapitalize="off" autocomplete="off" rows="${Math.max(8,DZ.code.split('\n').length+2)}">${esc(DZ.code)}</textarea><div class="btns esq"><button class="btn" data-act="rodar" ${DZ.running?'disabled':''}>${t('rodar')}</button><button class="btn ok" data-act="conferir" ${DZ.running?'disabled':''}>${t('conferir')}</button><button class="btn alt" data-act="recomecar">${t('recomecar')}</button>${DZ.tries>=3&&!DZ.sol?`<button class="btn alt" data-act="ver-sol">${t('verSol')}</button>`:''}</div>${DZ.msg&&!DZ.py?`<p class="aviso" role="status">${esc(DZ.msg)}</p>`:''}${pyAviso(DZ)}${DZ.status==='ok'?`<div class="fb fbrow" role="status">${snake('','hop')}<h3><span class="trofeu-novo">${I.trofeu}</span>${t('desafioOk')}</h3></div>`:''}<h3 class="ch">${t('saidaT')}</h3><pre class="code saida" aria-live="polite">${esc(DZ.out)}</pre>${erroHtml(DZ.out)}${DZ.status!=='ok'&&!DZ.sol?dicaHtml(d.solucao,d.inicial,Math.min(DZ.tries,2)):''}${DZ.status==='quase'?`<h3 class="ch">${t('esperado')}</h3><pre class="code saida">${esc(d.saida)}</pre>`:''}${DZ.sol?`<h3 class="ch">${t('verSol')}</h3>${codeBlock(d.solucao)}`:''}</div>${cenario(DZ.u)}</div>`}
// A tela é redesenhada a cada clique. Para quem usa teclado ou leitor de tela, o foco volta ao mesmo botão
// (ou ao botão principal, se ele sumiu) em vez de cair no começo da página.
function focoAntes(){const a=document.activeElement;if(!a||a===document.body||!app.contains(a)||!a.dataset||!a.dataset.act)return null;return {act:a.dataset.act,i:a.dataset.i,g:a.dataset.g,u:a.dataset.u}}
function focoDepois(k){if(!k)return;const a=document.activeElement;if(a&&a!==document.body&&app.contains(a))return;
  const sel=`[data-act="${k.act}"]`+(k.i!=null?`[data-i="${k.i}"]`:'')+(k.g!=null?`[data-g="${k.g}"]`:'')+(k.u!=null?`[data-u="${k.u}"]`:'');
  const alvo=[app.querySelector(sel),app.querySelector('[data-act="main"]'),app.querySelector('.lbody button:not([disabled])')].find(e=>e&&!e.disabled);if(alvo)alvo.focus({preventScroll:true})}
// ---------- Para a pessoa não desistir: dicas em degraus, erros em português e lembrete na agenda
// Dica 1: as peças (funções, comandos e operadores) que a solução usa e o código inicial ainda não tem.
function pecas(sol,ini){const tem=x=>ini.includes(x),out=[];
  const MOD=['np','pd','pl','plt','sns','math','statistics','random','datetime'];
  (sol.match(/\.?[A-Za-z_][\w.]*(?=\()/g)||[]).forEach(f=>{const ps=f.replace(/^\./,'').split('.'),k=f[0]==='.'||ps.length>1&&!MOD.includes(ps[0])?'.'+ps[ps.length-1]:ps.join('.');if(!tem(k+'(')&&!out.includes(k+'()'))out.push(k+'()')});
  ['for','while','if','elif','else','def','return','in'].forEach(k=>{if(new RegExp('\\b'+k+'\\b').test(sol)&&!new RegExp('\\b'+k+'\\b').test(ini.replace(/#.*$/gm,'')))out.push(k)});
  ['//','%','**','+=','-=','*=','==','>=','<='].forEach(o=>{if(sol.includes(o)&&!ini.includes(o)&&!out.includes(o))out.push(o)});
  return out}
// Dica 2: o esqueleto da solução, sem as contas. As linhas que já vêm no código inicial ficam iguais.
function esqueleto(sol,ini){const base=new Set(ini.split('\n').map(l=>l.trim()));
  return sol.split('\n').map(l=>{const tr=l.trim(),ind=l.slice(0,l.length-l.trimStart().length);if(!tr||base.has(tr)||tr[0]==='#')return l;let m;
    if(m=tr.match(/^(for|while|if|elif|def|with)\b/))return ind+m[1]+' ...:';
    if(/^else\s*:/.test(tr))return l;if(/^return\b/.test(tr))return ind+'return ...';
    if(m=tr.match(/^([\w.,\s\[\]"']+?)\s*(\+=|-=|\*=|\/=|=)(?!=)/))return ind+m[1].trim()+' '+m[2]+' ...';
    if(m=tr.match(/^([\w.]+)\(/))return ind+m[1]+'(...)';return ind+'...'}).join('\n')}
function dicaHtml(sol,ini,n){if(n<1)return '';const p=pecas(sol,ini||'');let h='';
  if(p.length)h+=`<div class="dica"><b>${t('dica')} 1</b> ${t('dicaPecas')} ${p.map(x=>`<code>${esc(x)}</code>`).join(' ')}</div>`;
  if(n>=2||!p.length)h+=`<div class="dica"><b>${t('dica')} ${p.length?2:1}</b> ${t('dicaEsq')}${codeBlock(esqueleto(sol,ini||''))}</div>`;
  return h}
// Os erros mais comuns de quem começa, explicados em português (e em inglês simples).
const ERROS=[
 [/^IndentationError|^TabError/,()=>L('A indentação (os espaços no começo da linha) não está certa. Dentro de if, for e def, use 4 espaços, sempre iguais.','The indentation (the spaces at the start of the line) is off. Inside if, for and def, use 4 spaces, always the same.')],
 [/^SyntaxError.*expected ':'/,()=>L('Faltaram os dois-pontos (:) no fim da linha do if, for, while ou def.','The colon (:) is missing at the end of the if, for, while or def line.')],
 [/^SyntaxError.*(never closed|unterminated|EOF|unmatched)/,()=>L('Algum parêntese, colchete ou aspas abriu e não fechou (ou fechou sobrando).','A parenthesis, bracket or quote was opened and never closed (or closed one time too many).')],
 [/^SyntaxError/,()=>L('O Python não entendeu como uma linha foi escrita. Confira parênteses, aspas, vírgulas e dois-pontos.','Python could not read how a line is written. Check parentheses, quotes, commas and colons.')],
 [/^NameError: name '(.+?)'/,m=>L(`O nome ${m[1]} ainda não existe. Confira se escreveu igual (maiúsculas contam) e se criou a variável antes de usar. Texto precisa de aspas.`,`The name ${m[1]} does not exist yet. Check the spelling (case matters) and that you created it before using it. Text needs quotes.`)],
 [/^UnboundLocalError/,()=>L('A variável foi usada dentro da função antes de receber um valor.','The variable was used inside the function before it got a value.')],
 [/^TypeError.*(can only concatenate|unsupported operand|must be str|not supported between)/,()=>L('Você misturou tipos, como texto com número. Converta antes com str(), int() ou float().','You mixed types, like text and a number. Convert first with str(), int() or float().')],
 [/^TypeError.*not callable/,()=>L('Você usou () em algo que não é função. Confira se não deu a uma variável o nome de uma função.','You used () on something that is not a function. Check that no variable took a function name.')],
 [/^TypeError.*(missing|positional argument|takes)/,()=>L('A função recebeu argumentos a mais ou a menos. Confira quantos ela pede.','The function got too many or too few arguments. Check how many it expects.')],
 [/^TypeError/,()=>L('Um valor do tipo errado foi usado nessa operação. Confira o tipo com type().','A value of the wrong type was used here. Check its type with type().')],
 [/^ValueError.*invalid literal for int/,()=>L('Esse texto não vira número inteiro. Se tiver casas decimais, use float().','This text does not turn into a whole number. If it has decimals, use float().')],
 [/^ValueError/,()=>L('O tipo está certo, mas o valor não serve aqui.','The type is right, but the value does not work here.')],
 [/^ZeroDivisionError/,()=>L('Não existe divisão por zero. Confira o número de baixo da divisão.','You cannot divide by zero. Check the number you divide by.')],
 [/^IndexError/,()=>L('Você pediu uma posição que não existe. A contagem começa em 0, e a última posição é len(x) - 1.','You asked for a position that does not exist. Counting starts at 0, and the last position is len(x) - 1.')],
 [/^KeyError: (.+)/,m=>L(`A chave ${m[1]} não existe no dicionário (ou essa coluna não existe na tabela). Confira a grafia, ou use .get().`,`The key ${m[1]} is not in the dictionary (or that column is not in the table). Check the spelling, or use .get().`)],
 [/^AttributeError: '(\w+)' object has no attribute '(\w+)'/,m=>L(`Um valor do tipo ${m[1]} não tem ${m[2]}. Confira o nome e o tipo da variável.`,`A ${m[1]} value has no ${m[2]}. Check the name and the variable's type.`)],
 [/^AttributeError/,()=>L('Esse valor não tem esse método ou atributo. Confira o nome e o tipo da variável.','This value has no such method or attribute. Check the name and the variable\'s type.')],
 [/^(ModuleNotFoundError|ImportError)/,()=>L('Esse pacote não está disponível aqui. Confira o nome no import. No navegador há numpy, pandas, matplotlib e polars.','That package is not available here. Check the name in the import. In the browser you have numpy, pandas, matplotlib and polars.')],
 [/^RecursionError/,()=>L('A função chamou a si mesma sem parar. Falta um caso que encerra.','The function kept calling itself. A stopping case is missing.')]];
const erroPt=u=>{for(const [re,f] of ERROS){const m=u.match(re);if(m)return tr(f(m))}return ''};
function erroHtml(out){const ls=String(out||'').trim().split('\n'),u=(ls[ls.length-1]||'').trim();if(!/^\w+(Error|Exception)\b/.test(u))return '';
  const x=erroPt(u);return x?`<p class="erropt" role="note"><b>${t('erroPt')}</b> ${esc(x)}</p>`:''}
function caixaLembrete(){return `<div class="modal" role="dialog" aria-modal="true" aria-labelledby="lemT"><div class="mbox"><div class="fbrow">${snake('','hop')}<h3 id="lemT">${t('lembreteT')}</h3></div><p>${t('lembreteTx')}</p><label class="hint" for="lemHora">${t('lembreteHora')}</label><input class="field" type="time" id="lemHora" value="${esc(lsGet(KL)||'20:00')}"><div class="btns"><button class="btn" data-act="lembrete-baixar">${t('lembreteBaixar')}</button><button class="btn alt" data-act="lembrete-fechar">${t('certFechar')}</button></div></div></div>`}
const KL='trilha-python-lembrete';
// Gera um evento diário (.ics) que qualquer agenda abre. Nada vai para servidor nenhum.
function baixarLembrete(){const el=document.getElementById('lemHora'),hm=/^\d\d:\d\d$/.test(el&&el.value)?el.value:'20:00';lsSet(KL,hm);
  const p=n=>String(n).padStart(2,'0'),d=new Date(),dia=`${d.getFullYear()}${p(d.getMonth()+1)}${p(d.getDate())}`,agora=new Date().toISOString().replace(/[-:]/g,'').replace(/\.\d+/,'');
  const url=location.origin+location.pathname,linha=x=>String(x).replace(/[\\,;]/g,m=>'\\'+m);
  const ics=['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//Code Fauna//Coral.py//PT','BEGIN:VEVENT',`UID:coral-py-lembrete-${Date.now()}@code-fauna`,`DTSTAMP:${agora}`,`DTSTART:${dia}T${hm.replace(':','')}00`,'DURATION:PT10M','RRULE:FREQ=DAILY',`SUMMARY:${linha(t('lembreteEv'))}`,`DESCRIPTION:${linha(t('lembreteDesc')+' '+url)}`,`URL:${url}`,'BEGIN:VALARM','ACTION:DISPLAY',`DESCRIPTION:${linha(t('lembreteEv'))}`,'TRIGGER:PT0M','END:VALARM','END:VEVENT','END:VCALENDAR'].join('\r\n');
  const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([ics],{type:'text/calendar'}));a.download='coral-py-lembrete.ics';document.body.appendChild(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove()},1000)}
// As páginas de cada mundo (mundos/<nome>/) apontam para #mundo-N: na primeira vez que o mapa aparece, rola até ele.
let mundoAlvo=(/^#mundo-(\d+)$/.exec(location.hash)||[])[1];
function render(){const foco=focoAntes();desenhar();focoDepois(foco);if(mundoAlvo&&!R&&!DZ){const el=document.getElementById('mundo-'+mundoAlvo);if(el){mundoAlvo=null;el.scrollIntoView({block:'start'})}}}
function desenhar(){if(RIO.aberto)RIO.desenhar();else if(DZ)renderDesafio();else if(R)renderLesson();else if(!U&&!jaJoga()&&(auth==='carregando'||auth==='fora'))renderBoasVindas();else{renderMap();if(lembreteAberto){app.insertAdjacentHTML('beforeend',caixaLembrete());const f=document.getElementById('lemHora');if(f)f.focus()}if(convite&&usaNuvem&&!U)app.insertAdjacentHTML('beforeend',caixaConvite(true));if(certAberto){app.insertAdjacentHTML('beforeend',caixaCert());const f=document.getElementById('certNome');if(f)f.focus()}if(apagando&&U){app.insertAdjacentHTML('beforeend',caixaApagar());const b=document.querySelector('[data-act=apagar-nao]');if(b)b.focus()}}document.documentElement.lang=S.lang==='pt'?'pt-BR':'en'}
let toastT;function toast(m){let el=document.querySelector('.toast');if(!el){el=document.createElement('div');el.className='toast';el.setAttribute('role','status');document.body.appendChild(el)}el.textContent=m;clearTimeout(toastT);toastT=setTimeout(()=>el.remove(),2200)}
function main(){if(!R||R.end||R.fail)return;if(R.q[0].intro||R.phase==='fb')next();else if(canCheck()){if(R.q[0].q.k==='py')rodarLicao(true);else check()}}
// Mini desafio dentro da lição: roda o Python da pessoa no mesmo worker dos desafios e compara a saída.
async function rodarLicao(conferir){if(!R||R.running)return;const el=document.getElementById('pyl');if(el)R.code=el.value;
  const eu=R;R.running=true;R.py='';R.pyConf=conferir;R.pyMsg=pyPronto?t('rodando'):t('carregandoPy');R.pyOut='';render();
  const r=await trabalhando(rodarPy(R.code,pyLento(eu)),'.cenario .sn,.intro .sn');if(R!==eu)return;R.running=false;R.pyMsg='';R.py='';if(pyFalhou(eu,r,rodarLicao))return;R.pyOut=r.out.replace(/\n$/,'');
  if(conferir){const q=R.q[0].q;R.pyOk=r.ok&&normSaida(r.out)===normSaida(q.out);R.pyCod=R.pyCod||{};R.pyTent=R.pyTent||{};R.pyCod[q.id]=R.code;if(!R.pyOk)R.pyTent[q.id]=(R.pyTent[q.id]||0)+1;check()}else render()}

document.addEventListener('click',e=>{const b=e.target.closest('[data-act]');if(!b||b.disabled)return;const a=b.dataset.act,i=+b.dataset.i;if((a==='open'&&+b.dataset.g>0&&!trancada(+b.dataset.g)||a==='treinar'||a==='nivel'||a==='desafio'&&UNITS[+b.dataset.u].ls.every(l=>S.done[l.id]))&&porta(Object.assign({},b.dataset)))return;if(a!=='main'||R&&(R.q[0].intro||R.phase==='fb'))sfx(a==='open'?'go':'tap');
  if(a==='lang'){S.lang=b.dataset.v;save();render()}
  else if(a==='open'){const g=+b.dataset.g;if(trancada(g))toast(t('lock'));else startLesson(g)}
  else if(a==='reset'){if(!separado(e))return;if(resetArm){esvaziar(U&&U.id);resetArm=false}else{resetArm=true;setTimeout(()=>{if(resetArm){resetArm=false;if(!R)render()}},4000)}render()}
  else if(a==='quit'||a==='home'){pyLarga();R=null;render();window.scrollTo(0,0)}
  else if(a==='retry')repetir();
  else if(a==='main')main();
  else if(a==='ajuda-sim'){R.help='open';render()}
  else if(a==='ajuda-nao'){R.help=null;render()}
  else if(a==='entrar')entrar(b.dataset.v);
  else if(a==='treinar')startTreino();
  else if(a==='baixar')baixarDados();
  else if(a==='fonte'){lsSet(KF,lsGet(KF)==='1'?'0':'1');aplicarFonte();render();const f=document.querySelector('[data-act=fonte]');if(f)f.focus()}
  else if(a==='cert'){R=null;certAberto=true;certEst={st:'',msg:'',cert:null};render();const C=CF_CERT();if(U&&sb&&!certProva&&C&&C.temProva)C.temProva(sb,'py').then(s=>{if(s&&certAberto&&!certEst.st&&!certEst.cert){certProva=true;const b=document.querySelector('.cert-prova');if(b)b.textContent=t('certProva')}})}
  else if(a==='meta'){S.meta=(S.meta||1)%3+1;save();render();toast(t('metaNova').replace('{n}',S.meta))}
  else if(a==='lembrete'){lembreteAberto=true;render()}
  else if(a==='lembrete-fechar'){lembreteAberto=false;render()}
  else if(a==='lembrete-baixar'){baixarLembrete();lembreteAberto=false;render();toast(t('lembreteOk'))}
  else if(a==='recarregar')recarregar();
  else if(a==='cert-fechar'){certAberto=false;render()}
  else if(a==='cert-baixar')emitirCert();
  else if(a==='cert-local')baixarCert();
  else if(a==='apagar'){separado(e);apagando=true;render()}
  else if(a==='apagar-nao'){apagando=false;render()}
  else if(a==='apagar-sim'){if(!separado(e))return;b.disabled=true;apagarConta()}
  else if(a==='metricas'){lsSet(KM,lsGet(KM)==='0'?'1':'0');if(lsGet(KM)==='0')filaEv=[];render()}
  else if(a==='nivel'){lsSet(KV,'1');startNivel()}
  else if(a==='desafio'){const ui=+b.dataset.u;if(UNITS[ui].ls.every(l=>S.done[l.id]))abrirDesafio(ui);else toast(t('desafioLock'))}
  else if(a==='fecha-desafio'){pyLarga();DZ=null;render();window.scrollTo(0,0)}
  else if(a==='rodar')acaoRodar(false);
  else if(a==='py-rodar')rodarLicao(false);
  else if(a==='py-denovo')pyDeNovo();
  else if(a==='conferir')acaoRodar(true);
  else if(a==='recomecar'){DZ.code=DZ.d.inicial;lsSet(KR+DZ.d.id,DZ.code);DZ.out='';DZ.status='';render()}
  else if(a==='ver-sol'){DZ.sol=true;render()}
  else if(a==='visitante'){lsSet(KV,'1');render();window.scrollTo(0,0)}
  else if(a==='convite'){RIO.fechar();convite=true;render();focoConvite()}
  else if(a==='conta-denovo'){auth='fora';foraDoAr=false;render();conectar()}
  else if(a==='conv-nao'){lsSet(KC,String(feitas()));convite=pedir=foraDoAr=false;erroDaVolta=null;try{sessionStorage.removeItem(KPED)}catch(e){}if(R&&R.end)R.end.conv=false;render()}
  else if(a==='sair')sair();
  else if(a==='opt'){R.sel=i;render()}
  else if(a==='bank'){const q=R.q[0].q;if(!(q.k==='gap'&&R.built.length>=q.gaps.length))R.built.push(i);render()}
  else if(a==='som'){const v=!algumSom();guardarSons(v,v);render()}
  else if(a==='sons'){guardarSons(!SOM,VOZ.ligada());render();const f=document.querySelector('[data-act=sons]');if(f)f.focus()}
  else if(a==='som-bicho'){guardarSons(SOM,!VOZ.ligada());render();const f=document.querySelector('[data-act=som-bicho]');if(f)f.focus();VOZ.falar()}
  else if(a==='unb'){R.built.splice(i,1);render()}
});
document.addEventListener('input',e=>{if(e.target.id==='cod'&&DZ){DZ.code=e.target.value;lsSet(KR+DZ.d.id,DZ.code);return}if(e.target.id==='pyl'&&R){R.code=e.target.value;const g=document.getElementById('go');if(g)g.disabled=!canCheck();return}if(e.target.id==='ans'&&R){R.txt=e.target.value;const g=document.getElementById('go');if(g)g.disabled=!canCheck()}});
let escEditor=false;
document.addEventListener('keydown',e=>{if(convite&&!U&&e.key==='Escape'&&document.querySelector('.modal [data-act=conv-nao]')){document.querySelector('.modal [data-act=conv-nao]').click();return}if(lembreteAberto&&e.key==='Escape'){lembreteAberto=false;render();return}if(lembreteAberto&&e.key==='Enter'&&e.target.id==='lemHora'){baixarLembrete();lembreteAberto=false;render();toast(t('lembreteOk'));return}if(certAberto&&e.key==='Escape'){certAberto=false;render();return}if(certAberto&&e.key==='Enter'&&e.target.id==='certNome'){sb&&U?emitirCert():baixarCert();return}if(apagando&&e.key==='Escape'){apagando=false;render();return}if(convite&&e.key==='Escape'){convite=false;render();return}
  if(DZ){const ed=e.target.id==='cod';
    if(ed&&e.key==='Tab'&&!e.shiftKey&&!escEditor){e.preventDefault();e.target.setRangeText('    ',e.target.selectionStart,e.target.selectionEnd,'end');DZ.code=e.target.value;return}
    escEditor=ed&&e.key==='Escape';if(ed&&(e.ctrlKey||e.metaKey)&&e.key==='Enter'){e.preventDefault();acaoRodar(false)}
    else if(!ed&&e.key==='Escape'){pyLarga();DZ=null;render()}return}
  if(R&&e.target.id==='pyl'){
    if(e.key==='Tab'&&!e.shiftKey&&!escEditor){e.preventDefault();e.target.setRangeText('    ',e.target.selectionStart,e.target.selectionEnd,'end');R.code=e.target.value;return}
    escEditor=e.key==='Escape';if(e.key==='Enter'&&(e.ctrlKey||e.metaKey)){e.preventDefault();main()}return}
  if(!R)return;if(R.help){if(e.key==='Escape'){R.help=null;render()}return}if(e.key==='Enter'){if(R.end&&!e.repeat&&e.target.closest('button,a'))return;e.preventDefault();if(R.end&&e.repeat)return;if(R.recarga){recarregar();return}if(R.end){app.querySelector('.btns .btn').click();return}if(R.fail){repetir();return}main()}
  else if(e.key==='Escape'){R=null;render()}
  else if(/^[1-4]$/.test(e.key)&&R.phase==='ask'&&R.q[0].q&&R.q[0].q.k==='mc'&&document.activeElement.id!=='ans'){R.sel=R.ord[+e.key-1];render()}});

async function start(d){try{await carregarConteudo()}catch(e){app.innerHTML=`<p class="wrap" style="padding-top:40px">${S.lang==='en'?'Could not load the lessons. Check your connection and reload the page.':'Não deu para carregar as lições. Confira a conexão e recarregue a página.'}</p>`;return}let x=d&&d.S;if(!x){try{x=doAparelho()}catch(e){}}if(x&&typeof x==='object')S=Object.assign(S,x);S.rev=S.rev||{};S.desafios=S.desafios||{};const alvoRio=/^#rio(?:\/(a\d\d))?$/.exec(location.hash);if(alvoRio){lsSet(KV,'1');RIO.abrir(alvoRio[1])}else render();ev('inicio');if(usaNuvem)conectar()}
// O nível avançado mora em js/rio/: recebe daqui o que precisa do jogo.
const RIO=window.CoralRio({porta,app,esc,t,tr,snake,scene,topBar,I,PX,KR,lsGet,lsSet,save,sfx,confetti,marcarDia,ev,toast,erroPt,ajustarBarra,render,nome:JOGO.nome,praise:()=>t('right')[Math.floor(Math.random()*4)],S:()=>S,ALL:()=>ALL,UNITS:()=>UNITS});
start({});
}
