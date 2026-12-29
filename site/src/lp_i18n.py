"""Traduções da LP do CSBoost. Chave = texto em português como está no tpl.html.

T: textos de conteúdo (nós de texto e atributos alt/aria-label/content).
RAW: trechos exatos do HTML/JS/JSON-LD trocados literalmente.
"""

T = {
    # depoimentos
    "Quem já usa": ("Quién ya lo usa", "People using it"),
    "O que a galera comentou depois de rodar o CSBoost no próprio PC.": (
        "Lo que comentó la gente después de usar CSBoost en su propia PC.",
        "What players said after running CSBoost on their own PC."),
    "Caraca, meu irmão, o meu estava em 54 de 100, kkkkk. Agora ficou show: 100. Acho que estava rodando na integrada, sendo que tenho uma RTX 5060 de 8 GB.": (
        "Hermano, el mío estaba en 54 de 100, jajaja. Ahora quedó genial: 100. Creo que estaba corriendo en la integrada, y eso que tengo una RTX 5060 de 8 GB.",
        "Bro, mine was at 54 out of 100, lol. Now it's great: 100. I think it was running on the integrated GPU, even though I have an 8 GB RTX 5060."),
    "Já estava em 88, mas agora tá filé. Top demais, mano.": (
        "Ya estaba en 88, pero ahora quedó joya. Buenísimo, hermano.",
        "It was already at 88, but now it's spot on. Awesome, man."),
    "Acabei de baixar e já tô usando. Vai longe, meu mano.": (
        "Lo acabo de bajar y ya lo estoy usando. Va a llegar lejos, hermano.",
        "Just downloaded it and I'm already using it. This is going places, bro."),
    "Conhecendo agora. Tu é um herói, valeu!": (
        "Recién lo conozco. Eres un héroe, ¡gracias!",
        "Just found it. You're a hero, thanks!"),
    "Rapaz, vi aqui. Que incrível, hein!": (
        "Vaya, lo acabo de ver. ¡Qué increíble!",
        "Man, just saw this. Pretty amazing!"),
    "Testei aqui, mano. Aplicativo bom demais. Meu PC já estava bem otimizado, mas tinha algumas coisas faltando que o aplicativo fez pra mim. Tem a parte de limpeza de cache e shaders, e as configs dos pros. Tô começando a produzir conteúdo no YouTube e fiz até um vídeo mostrando ele, kkk.": (
        "Lo probé, hermano. La app es buenísima. Mi PC ya estaba bastante optimizada, pero le faltaban algunas cosas que la app hizo por mí. Tiene la limpieza de caché y shaders, y las configs de los pros. Estoy empezando a hacer contenido en YouTube y hasta grabé un video mostrándola, jaja.",
        "Tested it, man. Really good app. My PC was already pretty optimized, but some things were missing and the app did them for me. It has cache and shader cleanup, plus the pro configs. I'm starting to make YouTube content and even made a video showing it, lol."),
    "Comentários reais no post de lançamento, num grupo de CS2 do Facebook. A nota é a do painel do CSBoost, de 0 a 100.": (
        "Comentarios reales en la publicación de lanzamiento, en un grupo de CS2 de Facebook (traducidos del portugués). La nota es la del panel de CSBoost, de 0 a 100.",
        "Real comments on the launch post in a Brazilian CS2 Facebook group (translated from Portuguese). The score is CSBoost's dashboard score, from 0 to 100."),
    # cabeçalho e meta
    "CSBoost | otimizador grátis para mais FPS no CS2 (Windows)": (
        "CSBoost | optimizador gratis para más FPS en CS2 (Windows)",
        "CSBoost | free optimizer for more FPS in CS2 (Windows)"),
    "O CSBoost faz um Raio-X do Windows, corrige o que segura seu FPS no CS2 e deixa desfazer tudo. Grátis, sem anúncio, código aberto e sem tocar no jogo.": (
        "CSBoost le hace unos Rayos X a Windows, corrige lo que frena tus FPS en CS2 y te deja deshacer todo. Gratis, sin anuncios, de código abierto y sin tocar el juego.",
        "CSBoost scans Windows, fixes what holds back your FPS in CS2 and lets you undo everything. Free, ad-free, open source and it never touches the game."),
    "CSBoost | FPS mais estável no CS2, sem tocar no jogo": (
        "CSBoost | FPS más estables en CS2, sin tocar el juego",
        "CSBoost | steadier FPS in CS2, without touching the game"),
    "Raio-X do PC, ajustes do Windows reversíveis, benchmark com 1% low e configs de 30 pros. Grátis e de código aberto.": (
        "Rayos X de la PC, ajustes de Windows reversibles, benchmark con 1% low y configs de 30 pros. Gratis y de código abierto.",
        "PC scan, reversible Windows tweaks, a benchmark with 1% lows and configs from 30 pros. Free and open source."),
    "Tela inicial do CSBoost": ("Pantalla de inicio de CSBoost", "CSBoost home screen"),
    "CSBoost, início": ("CSBoost, inicio", "CSBoost, home"),
    "Principal": ("Principal", "Main"),
    "Como funciona": ("Cómo funciona", "How it works"),
    "Segurança": ("Seguridad", "Safety"),
    "Recursos": ("Funciones", "Features"),
    "Dúvidas": ("Preguntas", "FAQ"),
    "Ajuda": ("Ayuda", "Help"),
    "Mais de": ("Más de", "Over"),
    "downloads": ("descargas", "downloads"),
    "Central de ajuda": ("Centro de ayuda", "Help center"),
    "/ajuda/": ("/es/ayuda/", "/en/help/"),
    "/ajuda/aumentar-fps-cs2/": ("/es/ayuda/aumentar-fps-cs2/", "/en/help/increase-fps-cs2/"),
    "Como aumentar o FPS no CS2": ("Cómo aumentar los FPS en CS2", "How to increase FPS in CS2"),
    "Baixar grátis": ("Descargar gratis", "Download free"),
    # hero
    "Otimizador gratuito para CS2": ("Optimizador gratuito para CS2", "Free optimizer for CS2"),
    "O CSBoost faz um Raio-X do Windows, mostra o que está segurando o seu desempenho e corrige com um clique. Cada ajuste guarda o valor de antes e pode ser desfeito.": (
        "CSBoost le hace unos Rayos X a Windows, te muestra lo que está frenando tu rendimiento y lo corrige con un clic. Cada ajuste guarda el valor anterior y se puede deshacer.",
        "CSBoost scans Windows, shows what is holding back your performance and fixes it in one click. Every tweak keeps the previous value and can be undone."),
    "Ver como funciona": ("Ver cómo funciona", "See how it works"),
    "Windows 10 e 11 · 64 bits ·": ("Windows 10 y 11 · 64 bits ·", "Windows 10 and 11 · 64-bit ·"),
    "Grátis e sem anúncio": ("Gratis y sin anuncios", "Free and ad-free"),
    "Código aberto": ("Código abierto", "Open source"),
    "Tudo reversível": ("Todo reversible", "Fully reversible"),
    "Tela inicial do CSBoost com a nota de desempenho do PC, os modos Seguro, Competitivo e PC fraco e o botão Otimizar agora": (
        "Pantalla de inicio de CSBoost con el puntaje de rendimiento de la PC, los modos Seguro, Competitivo y PC modesta y el botón Optimizar ahora",
        "CSBoost home screen with the PC performance score, the Safe, Competitive and Low-end PC modes and the Optimize now button"),
    "Ponto de restauração antes de qualquer ajuste": ("Punto de restauración antes de cualquier ajuste", "Restore point before any tweak"),
    "Não abre o processo do CS2": ("No abre el proceso de CS2", "Never opens the CS2 process"),
    # sintomas
    "O que segura seu FPS": ("Lo que frena tus FPS", "What holds your FPS back"),
    "Muitas vezes o problema não é o PC. É o Windows": ("Muchas veces el problema no es la PC. Es Windows", "Often the problem is not your PC. It is Windows"),
    "configurado para outra coisa": ("configurado para otra cosa", "set up for something else"),
    "Estes são casos que o Raio-X encontra com frequência. Nenhum deles aparece na tela até alguém ir procurar.": (
        "Estos son casos que los Rayos X encuentran seguido. Ninguno aparece en pantalla hasta que alguien los busca.",
        "These are cases the PC Scan finds often. None of them shows up on screen until someone goes looking."),
    "Monitor de 144 Hz rodando a 60": ("Monitor de 144 Hz funcionando a 60", "A 144 Hz monitor running at 60"),
    "O Windows nem sempre usa a taxa máxima do monitor. Você pagou por um monitor rápido e joga vendo menos quadros.": (
        "Windows no siempre usa la frecuencia máxima del monitor. Pagaste por un monitor rápido y juegas viendo menos cuadros.",
        "Windows does not always use your monitor's maximum refresh rate. You paid for a fast monitor and play seeing fewer frames."),
    "Notebook usando a placa integrada": ("Notebook usando la placa integrada", "Laptop using the integrated GPU"),
    "Em notebook com duas placas de vídeo, o CS2 pode abrir na mais fraca. A diferença de FPS costuma ser grande.": (
        "En notebooks con dos placas de video, CS2 puede abrirse en la más débil. La diferencia de FPS suele ser grande.",
        "On laptops with two graphics cards, CS2 can open on the weaker one. The FPS difference is usually big."),
    "Plano de energia Equilibrado": ("Plan de energía Equilibrado", "Balanced power plan"),
    "Ele baixa o clock do processador quando acha que não precisa, e as quedas aparecem justo no meio da troca.": (
        "Baja la frecuencia del procesador cuando cree que no hace falta, y las caídas aparecen justo en medio del tiroteo.",
        "It lowers the processor clock when it thinks it is not needed, and the drops show up right in the middle of a fight."),
    "Gravação em segundo plano ligada": ("Grabación en segundo plano activada", "Background recording turned on"),
    "A Xbox Game Bar pode ficar gravando os últimos minutos de jogo o tempo todo, usando GPU e disco.": (
        "La Xbox Game Bar puede quedarse grabando los últimos minutos de juego todo el tiempo, usando GPU y disco.",
        "Xbox Game Bar can keep recording the last minutes of gameplay all the time, using GPU and disk."),
    # como funciona
    "Do diagnóstico ao teste, em": ("Del diagnóstico a la prueba, en", "From diagnosis to testing, in"),
    "quatro": ("cuatro", "four"),
    "passos": ("pasos", "steps"),
    "Nada fica escondido. Você vê o que cada ajuste faz antes de aplicar e confere depois se ele continua lá.": (
        "Nada queda oculto. Ves qué hace cada ajuste antes de aplicarlo y después compruebas si sigue ahí.",
        "Nothing is hidden. You see what each tweak does before applying it and check afterwards that it is still there."),
    "Passos": ("Pasos", "Steps"),
    "Raio-X do PC": ("Rayos X de la PC", "PC Scan"),
    "Escolha o modo": ("Elige el modo", "Pick a mode"),
    "Otimize com rede de proteção": ("Optimiza con red de seguridad", "Optimize with a safety net"),
    "Meça antes e depois": ("Mide antes y después", "Measure before and after"),
    "Analisa monitor, energia, placa de vídeo, memória e Windows, e ordena os problemas do maior impacto para o menor.": (
        "Analiza monitor, energía, placa de video, memoria y Windows, y ordena los problemas del mayor al menor impacto.",
        "Checks monitor, power, graphics card, memory and Windows, and sorts problems from biggest to smallest impact."),
    "Tela Raio-X do PC listando problemas como monitor em 60 Hz e plano de energia Equilibrado, cada um com o botão Corrigir": (
        "Pantalla Rayos X de la PC con problemas como monitor a 60 Hz y plan de energía Equilibrado, cada uno con el botón Corregir",
        "PC Scan screen listing problems such as a monitor at 60 Hz and the Balanced power plan, each with a Fix button"),
    "Seguro, Competitivo ou PC fraco. Cada ajuste mostra o que faz, o risco e se o ganho é comprovado.": (
        "Seguro, Competitivo o PC modesta. Cada ajuste muestra qué hace, el riesgo y si la mejora está comprobada.",
        "Safe, Competitive or Low-end PC. Each tweak shows what it does, its risk and whether the gain is proven."),
    "Tela Otimizações com os ajustes agrupados por categoria, etiquetas de risco e ganho comprovado": (
        "Pantalla Optimizaciones con los ajustes agrupados por categoría, etiquetas de riesgo y mejora comprobada",
        "Optimizations screen with tweaks grouped by category, risk labels and proven-gain tags"),
    "Antes de mudar qualquer coisa, o CSBoost cria um ponto de restauração do Windows e guarda o valor antigo de cada ajuste. No Histórico, cada um tem o botão Reverter.": (
        "Antes de cambiar cualquier cosa, CSBoost crea un punto de restauración de Windows y guarda el valor anterior de cada ajuste. En el Historial, cada uno tiene el botón Revertir.",
        "Before changing anything, CSBoost creates a Windows restore point and saves the previous value of every tweak. In History, each one has a Revert button."),
    "Tela Histórico mostrando os ajustes ativos, conferidos no Windows, com botão Reverter em cada um": (
        "Pantalla Historial con los ajustes activos, comprobados en Windows, con el botón Revertir en cada uno",
        "History screen showing active tweaks, checked in Windows, with a Revert button on each"),
    "O benchmark mede FPS médio, 1% low e engasgos enquanto você joga de verdade. Se não melhorou, você desfaz.": (
        "El benchmark mide FPS promedio, 1% low y tirones mientras juegas de verdad. Si no mejoró, lo deshaces.",
        "The benchmark measures average FPS, 1% lows and stutters while you actually play. If it did not improve, you undo it."),
    "Tela Benchmark comparando duas medições, com FPS médio, 1% low, 0,1% low e gráfico de frametime": (
        "Pantalla Benchmark comparando dos mediciones, con FPS promedio, 1% low, 0,1% low y gráfico de frametime",
        "Benchmark screen comparing two runs, with average FPS, 1% low, 0.1% low and a frametime chart"),
    "Dados de exemplo": ("Datos de ejemplo", "Sample data"),
    # segurança
    "Regra nº 1": ("Regla n.º 1", "Rule #1"),
    "Feito para não colocar": ("Hecho para no poner", "Built to never put"),
    "sua conta": ("tu cuenta", "your account"),
    "em risco": ("en riesgo", "at risk"),
    "O CSBoost mexe no Windows e nos arquivos de configuração que você mesmo poderia editar. No jogo, nunca.": (
        "CSBoost toca Windows y los archivos de configuración que tú mismo podrías editar. El juego, nunca.",
        "CSBoost changes Windows and the config files you could edit yourself. The game, never."),
    "O que o CSBoost faz": ("Lo que hace CSBoost", "What CSBoost does"),
    "O que ele nunca faz": ("Lo que nunca hace", "What it never does"),
    "Ajusta configurações do Windows: registro, plano de energia, taxa do monitor.": (
        "Ajusta configuraciones de Windows: registro, plan de energía, frecuencia del monitor.",
        "Adjusts Windows settings: registry, power plan, monitor refresh rate."),
    "Cria um ponto de restauração e guarda o valor de antes de cada ajuste.": (
        "Crea un punto de restauración y guarda el valor anterior de cada ajuste.",
        "Creates a restore point and saves the previous value of every tweak."),
    "Grava o": ("Guarda el", "Writes"),
    "só quando você pede.": ("solo cuando tú lo pides.", "only when you ask."),
    "Mede o FPS com o PresentMon, ferramenta oficial da Intel que lê eventos do próprio Windows.": (
        "Mide los FPS con PresentMon, la herramienta oficial de Intel que lee eventos del propio Windows.",
        "Measures FPS with PresentMon, Intel's official tool that reads events from Windows itself."),
    "Abrir, ler ou escrever na memória do": ("Abrir, leer o escribir la memoria de", "Open, read or write the memory of"),
    "Injetar código ou desenhar overlay dentro do jogo.": ("Inyectar código ni dibujar overlays dentro del juego.", "Inject code or draw overlays inside the game."),
    "Alterar arquivos do jogo além dos seus": ("Cambiar archivos del juego además de tus", "Change game files other than your"),
    "Sugerir": ("Sugerir", "Suggest"),
    ", que desliga o Trusted Mode.": (", que desactiva el Trusted Mode.", ", which turns off Trusted Mode."),
    "Essa regra está travada no código: a compilação falha se alguma função de acesso a processo aparecer. O código é aberto para qualquer um conferir no": (
        "Esta regla está bloqueada en el código: la compilación falla si aparece alguna función de acceso a procesos. El código es abierto para que cualquiera lo revise en",
        "This rule is locked into the code: the build fails if any process-access function shows up. The code is open for anyone to check on"),
    # pros
    "Configs de pros": ("Configs de pros", "Pro configs"),
    "Mira, sens e viewmodel de": ("Mira, sens y viewmodel de", "Crosshair, sens and viewmodel from"),
    "30 pros": ("30 pros", "30 pros"),
    ", prontas para copiar": (", listas para copiar", ", ready to copy"),
    "De FalleN a ZywOo, com a fonte e a data de conferência de cada jogador.": (
        "De FalleN a ZywOo, con la fuente y la fecha de revisión de cada jugador.",
        "From FalleN to ZywOo, with the source and check date for every player."),
    "Código da mira": ("Código de mira", "Crosshair code"),
    "para colar no jogo ou os comandos de console.": ("para pegar en el juego o los comandos de consola.", "to paste in the game, or the console commands."),
    "Conversor de sensibilidade:": ("Conversor de sensibilidad:", "Sensitivity converter:"),
    "a mesma sens do pro no DPI do seu mouse.": ("la misma sens del pro con el DPI de tu mouse.", "the pro's sens at your mouse's DPI."),
    "Nada é aplicado sozinho.": ("Nada se aplica solo.", "Nothing is applied automatically."),
    "Você vê e copia se quiser.": ("Tú lo ves y lo copias si quieres.", "You look and copy if you want."),
    "Tela Configs de pros com a lista de jogadores e a mira, sensibilidade e monitor do jogador selecionado": (
        "Pantalla Configs de pros con la lista de jugadores y la mira, sensibilidad y monitor del jugador elegido",
        "Pro configs screen with the player list and the selected player's crosshair, sensitivity and monitor"),
    # recursos
    "Tudo incluso": ("Todo incluido", "Everything included"),
    "Grátis de verdade,": ("Gratis de verdad,", "Truly free,"),
    "sem limite": ("sin límite", "no limits"),
    "de uso": ("de uso", "at all"),
    "Sem versão paga, sem anúncio e sem cota de otimizações.": ("Sin versión paga, sin anuncios y sin cupo de optimizaciones.", "No paid version, no ads and no optimization quota."),
    "Benchmark integrado": ("Benchmark integrado", "Built-in benchmark"),
    "FPS médio, 1% low, 0,1% low e engasgos, com gráfico de antes e depois e uma imagem pronta para compartilhar.": (
        "FPS promedio, 1% low, 0,1% low y tirones, con gráfico de antes y después y una imagen lista para compartir.",
        "Average FPS, 1% low, 0.1% low and stutters, with a before/after chart and a ready-to-share image."),
    "Conferência antes → agora": ("Comprobación antes → ahora", "Before → now check"),
    "Mostra o valor de antes, o que foi gravado e o que está no Windows agora. Se uma atualização desfez algo, você vê.": (
        "Muestra el valor anterior, lo que se guardó y lo que hay ahora en Windows. Si una actualización deshizo algo, lo ves.",
        "Shows the previous value, what was written and what is in Windows now. If an update undid something, you see it."),
    "Limpeza": ("Limpieza", "Cleanup"),
    "Temporários, relatórios de travamento e, se você quiser, cache de shaders. Mostra quanto vai liberar antes de apagar.": (
        "Temporales, informes de fallos y, si quieres, caché de shaders. Muestra cuánto va a liberar antes de borrar.",
        "Temp files, crash reports and, if you want, shader caches. Shows how much it will free before deleting."),
    "Teste do mouse": ("Prueba del mouse", "Mouse test"),
    "Mede a taxa de polling real do seu mouse e avisa se ele está em 125 Hz.": (
        "Mide la tasa de sondeo real de tu mouse y avisa si está en 125 Hz.",
        "Measures your mouse's real polling rate and warns you if it is at 125 Hz."),
    "Atualização automática": ("Actualización automática", "Automatic updates"),
    "Versões novas chegam assinadas e instalam sem perder seus ajustes.": (
        "Las versiones nuevas llegan firmadas y se instalan sin perder tus ajustes.",
        "New versions arrive signed and install without losing your tweaks."),
    "Desinstala limpo": ("Se desinstala limpio", "Uninstalls cleanly"),
    "Ao desinstalar, o CSBoost oferece desfazer todos os ajustes antes de sair.": (
        "Al desinstalar, CSBoost ofrece deshacer todos los ajustes antes de irse.",
        "When uninstalling, CSBoost offers to undo all tweaks before it goes."),
    "ajustes do Windows, cada um reversível": ("ajustes de Windows, cada uno reversible", "Windows tweaks, each one reversible"),
    "configs de pros conferidas": ("configs de pros revisadas", "checked pro configs"),
    "de instalador, leve no PC": ("de instalador, liviano para la PC", "installer, light on your PC"),
    "sem anúncio, sem assinatura": ("sin anuncios, sin suscripción", "no ads, no subscription"),
    # FAQ
    "Perguntas que todo mundo faz": ("Preguntas que todos hacen", "Questions everyone asks"),
    "Pode dar ban (VAC)?": ("¿Puede dar ban (VAC)?", "Can it get me banned (VAC)?"),
    "O CSBoost foi construído em cima dessa regra. Ele não abre o processo do jogo, não injeta nada e não altera arquivos do CS2 além do": (
        "CSBoost fue construido sobre esa regla. No abre el proceso del juego, no inyecta nada y no cambia archivos de CS2 además del",
        "CSBoost was built around that rule. It does not open the game process, injects nothing and does not change CS2 files other than the"),
    "que você pedir para salvar. Os ajustes são do Windows, os mesmos que você faria à mão no Painel de Controle.": (
        "que tú pidas guardar. Los ajustes son de Windows, los mismos que harías a mano en el Panel de control.",
        "you ask it to save. The tweaks are Windows settings, the same ones you would change by hand in Control Panel."),
    "O código é aberto, então qualquer um pode conferir o que ele faz.": (
        "El código es abierto, así que cualquiera puede revisar lo que hace.",
        "The code is open, so anyone can check what it does."),
    "Por que o Windows ou o antivírus avisam?": ("¿Por qué Windows o el antivirus muestran un aviso?", "Why do Windows or antivirus show a warning?"),
    "O instalador ainda não tem certificado de assinatura digital, que é pago e está a caminho. Programa novo, sem assinatura e que pede administrador costuma acionar o SmartScreen e a análise automática de alguns antivírus.": (
        "El instalador todavía no tiene certificado de firma digital, que ya está en camino. Un programa nuevo, sin firma y que pide administrador suele activar SmartScreen y el análisis automático de algunos antivirus.",
        "The installer does not have a code signing certificate yet; it is on the way. A new, unsigned program that asks for admin rights often triggers SmartScreen and some antivirus heuristics."),
    "Cada versão tem o SHA256 publicado e a análise no VirusTotal, com dezenas de antivírus:": (
        "Cada versión tiene el SHA256 publicado y el análisis en VirusTotal, con decenas de antivirus:",
        "Every version has its SHA256 published and a VirusTotal report with dozens of antivirus engines:"),
    "ver a análise da versão atual": ("ver el análisis de la versión actual", "see the report for the current version"),
    "Quanto FPS eu vou ganhar?": ("¿Cuántos FPS voy a ganar?", "How much FPS will I gain?"),
    "Depende do que estiver errado no seu PC. Num PC já bem configurado, o ganho é pequeno. Com o monitor em 60 Hz ou o notebook na placa integrada, a diferença é grande.": (
        "Depende de lo que esté mal en tu PC. En una PC ya bien configurada, la mejora es pequeña. Con el monitor a 60 Hz o la notebook en la placa integrada, la diferencia es grande.",
        "It depends on what is wrong with your PC. On an already well-tuned PC, the gain is small. With the monitor at 60 Hz or a laptop on the integrated GPU, the difference is big."),
    "Por isso o benchmark existe: meça antes, otimize e meça de novo no mesmo mapa.": (
        "Por eso existe el benchmark: mide antes, optimiza y vuelve a medir en el mismo mapa.",
        "That is why the benchmark exists: measure before, optimize and measure again on the same map."),
    "Como eu desfaço os ajustes?": ("¿Cómo deshago los ajustes?", "How do I undo the tweaks?"),
    "No Histórico, cada ajuste tem o botão Reverter, que volta o valor que estava antes. Dá para desfazer tudo de uma vez, e o desinstalador também oferece isso.": (
        "En el Historial, cada ajuste tiene el botón Revertir, que vuelve al valor anterior. Puedes deshacer todo de una vez, y el desinstalador también lo ofrece.",
        "In History, every tweak has a Revert button that restores the previous value. You can undo everything at once, and the uninstaller offers it too."),
    "Funciona em notebook?": ("¿Funciona en notebook?", "Does it work on laptops?"),
    "Sim. Um dos ajustes faz o CS2 sempre usar a placa de vídeo dedicada, e os ajustes que gastam mais bateria vêm com aviso.": (
        "Sí. Uno de los ajustes hace que CS2 use siempre la placa de video dedicada, y los ajustes que gastan más batería vienen con aviso.",
        "Yes. One tweak makes CS2 always use the dedicated graphics card, and tweaks that use more battery come with a warning."),
    "É grátis mesmo?": ("¿Es gratis de verdad?", "Is it really free?"),
    "É. Sem anúncio, sem limite e sem versão paga. Se quiser apoiar o projeto, tem o": (
        "Sí. Sin anuncios, sin límite y sin versión paga. Si quieres apoyar el proyecto, está el",
        "Yes. No ads, no limits and no paid version. If you want to support the project, there is"),
    "Me paga um café": ("Invítame un café", "Buy me a coffee"),
    "Serve para outros jogos?": ("¿Sirve para otros juegos?", "Does it work for other games?"),
    "Os ajustes do Windows valem para qualquer jogo. As partes específicas, como configs de pros, autoexec e benchmark, são do CS2.": (
        "Los ajustes de Windows sirven para cualquier juego. Las partes específicas, como configs de pros, autoexec y benchmark, son de CS2.",
        "The Windows tweaks apply to any game. The specific parts, like pro configs, autoexec and the benchmark, are for CS2."),
    # CTA final e rodapé
    "Rode o Raio-X e veja o que está": ("Pasa los Rayos X y mira lo que está", "Run the PC Scan and see what is"),
    "segurando": ("frenando", "holding back"),
    "seu FPS": ("tus FPS", "your FPS"),
    "Leva um minuto. Se não gostar, desfaz tudo.": ("Lleva un minuto. Si no te gusta, deshaces todo.", "It takes a minute. If you don't like it, undo everything."),
    "Análise no VirusTotal": ("Análisis en VirusTotal", "VirusTotal report"),
    "Código no GitHub": ("Código en GitHub", "Code on GitHub"),
    "Assinatura de código: free code signing provided by": ("Firma de código: free code signing provided by", "Code signing: free code signing provided by"),
    "(em implantação; versões assinadas indicadas nas notas de cada release).": (
        "(en implementación; las versiones firmadas se indican en las notas de cada release).",
        "(being rolled out; signed versions are noted in each release's notes)."),
    "Otimizador gratuito de Windows para CS2. Feito no Brasil.": ("Optimizador gratuito de Windows para CS2. Hecho en Brasil.", "Free Windows optimizer for CS2. Made in Brazil."),
    "Navegação": ("Navegación", "Navigation"),
    "Projeto": ("Proyecto", "Project"),
    "Código-fonte": ("Código fuente", "Source code"),
    "Todas as versões": ("Todas las versiones", "All versions"),
    "Jafet Ramirez. CSBoost é software livre sob a licença": ("Jafet Ramirez. CSBoost es software libre bajo la licencia", "Jafet Ramirez. CSBoost is free software under the"),
    ". Privacidade: o app não coleta nem envia dados; só consulta o GitHub para saber se há versão nova.": (
        ". Privacidad: la app no recopila ni envía datos; solo consulta GitHub para saber si hay una versión nueva.",
        " license. Privacy: the app does not collect or send data; it only checks GitHub for new versions."),
    "Counter-Strike 2 e Steam são marcas da Valve Corporation. O CSBoost é um projeto independente, sem afiliação nem endosso da Valve.": (
        "Counter-Strike 2 y Steam son marcas de Valve Corporation. CSBoost es un proyecto independiente, sin afiliación ni aval de Valve.",
        "Counter-Strike 2 and Steam are trademarks of Valve Corporation. CSBoost is an independent project, not affiliated with or endorsed by Valve."),
    "Baixar no PC": ("Descargar en la PC", "Download on PC"),
    "O CSBoost é para PC com Windows": ("CSBoost es para PC con Windows", "CSBoost is for Windows PCs"),
    "Mande o link para abrir no computador.": ("Envía el link para abrirlo en la computadora.", "Send the link to open it on your computer."),
    "Enviar link": ("Enviar link", "Send link"),
}

# Trechos literais (HTML, JS, JSON-LD) — (pt, es, en)
RAW = [
    ('data-anim="sobe">Direto do <em>grupo de CS</em></h2>',
     'data-anim="sobe">Directo desde el <em>grupo de CS</em></h2>',
     'data-anim="sobe">Straight from the <em>CS group</em></h2>'),
    ('data-texto>FPS mais <em>estável</em> no CS2, sem tocar no jogo</h1>',
     'data-texto>FPS más <em>estables</em> en CS2, sin tocar el juego</h1>',
     'data-texto><em>Steadier</em> FPS in CS2, without touching the game</h1>'),
    ('<html lang="pt-BR">', '<html lang="es">', '<html lang="en">'),
    ('content="pt_BR"', 'content="es_LA"', 'content="en_US"'),
    ('"inLanguage": "pt-BR"', '"inLanguage": "es"', '"inLanguage": "en"'),
    ('"applicationSubCategory": "Otimizador de jogos"', '"applicationSubCategory": "Optimizador de juegos"', '"applicationSubCategory": "Game optimizer"'),
    ('"description": "Otimizador gratuito de Windows para Counter-Strike 2: Raio-X do PC, ajustes reversíveis, benchmark de FPS e configs de jogadores profissionais. Não toca no processo do jogo."',
     '"description": "Optimizador gratuito de Windows para Counter-Strike 2: Rayos X de la PC, ajustes reversibles, benchmark de FPS y configs de jugadores profesionales. No toca el proceso del juego."',
     '"description": "Free Windows optimizer for Counter-Strike 2: PC scan, reversible tweaks, FPS benchmark and pro player configs. It never touches the game process."'),
    ("toLocaleString('pt-BR'", "toLocaleString('es'", "toLocaleString('en'"),
    ("text:'Otimizador gratuito para CS2. Abre no PC:'", "text:'Optimizador gratuito para CS2. Ábrelo en la PC:'", "text:'Free optimizer for CS2. Open it on your PC:'"),
    ("b.textContent = 'Link copiado'", "b.textContent = 'Link copiado'", "b.textContent = 'Link copied'"),
    ('<span data-csb-tamanho>2,9 MB</span>', '<span data-csb-tamanho>2,9 MB</span>', '<span data-csb-tamanho>2.9 MB</span>'),
    ('<span class="csb-numero">R$ 0</span>', '<span class="csb-numero">$ 0</span>', '<span class="csb-numero">$0</span>'),
    ('aria-label="Idioma"', 'aria-label="Idioma"', 'aria-label="Language"'),
]

MARQUEE = {
    "es": ["Rayos X de la PC", "GPU dedicada en notebook", "Plan de energía", "Game DVR apagado",
           "Aceleración del mouse", "Benchmark con 1% low", "Configs de 30 pros", "Limpieza de caché",
           "Prueba de polling", "Deshace todo"],
    "en": ["PC Scan", "Dedicated GPU on laptops", "Power plan", "Game DVR off",
           "Mouse acceleration", "Benchmark with 1% lows", "Configs from 30 pros", "Cache cleanup",
           "Polling test", "Undo everything"],
}
