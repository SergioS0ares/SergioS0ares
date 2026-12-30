"""Conteúdo do perfil. Todo texto vem em par (português, inglês)."""

USUARIO = 'SergioS0ares'
REPO = f'https://github.com/{USUARIO}/{USUARIO}'
LINKS = {
    'linkedin': 'https://www.linkedin.com/in/sergio-soares-eng/',
    'email': 'mailto:sergiosoares0226@gmail.com',
    'portfolio': 'https://sergios0ares.github.io/meu-portifolio-angular/',
    'readme_en': f'{REPO}/blob/main/README.en.md',
    'perfil': f'https://github.com/{USUARIO}',
}


def gh(repo):
    return repo if repo.startswith('http') else f'https://github.com/{repo if "/" in repo else USUARIO + "/" + repo}'


# faixas: chave, título pt, título en, nível Y, camada (0 grama, 1 terra, 2 pedra, 3 ardósia)
FAIXAS = [
    ('ficha', 'FICHA DO JOGADOR', 'PLAYER SHEET', 64, 0),
    ('modo', 'MODO DE JOGO', 'GAME MODE', 60, 0),
    ('projetos', 'PROJETOS', 'PROJECTS', 48, 1),
    ('faculdade', 'PROJETOS DA FACULDADE', 'COLLEGE PROJECTS', 32, 1),
    ('aberto', 'CÓDIGO ABERTO', 'OPEN SOURCE', 8, 2),
    ('inventario', 'INVENTÁRIO', 'INVENTORY', -16, 3),
    ('trabalho', 'COMO EU TRABALHO', 'HOW I WORK', -32, 3),
    ('mina', 'MINA COLETIVA', 'COMMUNITY MINE', -48, 3),
    ('atividade', 'ATIVIDADE', 'ACTIVITY', -56, 3),
    ('linguagens', 'LINGUAGENS', 'LANGUAGES', -60, 3),
]

CARGO = ('desenvolvedor de software · Java, Angular e Python', 'software developer · Java, Angular and Python')

FICHA_STATS = [
    (('classe', 'class'), ('dev full stack', 'full stack dev')),
    (('trabalho', 'job'), ('desenvolvedor de software na Corejur', 'software developer at Corejur')),
    (('formação', 'education'), ('Engenharia de Software · SENAI FATESG · formado', 'B.Sc. Software Engineering · SENAI FATESG')),
    # o último é preenchido com o número de repositórios públicos
]

HISTORIA = (
    [
        'Oi, eu sou o **Sérgio**. Em 2022 entrei em **Engenharia de Software no SENAI FATESG** e comecei pelo Java: um jogo da velha feito com matriz no primeiro período, depois árvore AVL e padrões de projeto.',
        'Em 2023 entrei como estagiário na **Corejur**, automatizando processos da área jurídica. Lá aprendi a desenhar fluxos em **BPMN**, colocar regras em **DMN** e fazer tudo rodar no **Camunda**, com telas em JSF/PrimeFaces e integrações em Python. Hoje sou **desenvolvedor de software** no mesmo time e também crio ferramentas com IA que deixam o trabalho mais rápido.',
        'Nos projetos integradores da faculdade vieram sistemas de verdade: uma locadora de carros, denúncia de crime ambiental, um e-commerce e entrega de marmita com a rota resolvida como problema do caixeiro-viajante. Fora do expediente continuo criando: cardápio digital, gerador de documentos, gestão de ateliê, uma base multi-inquilino e addons para o Minecraft Bedrock.',
    ],
    [
        "Hi, I'm **Sérgio**. In 2022 I started **Software Engineering at SENAI FATESG** and began with Java: a tic-tac-toe game built on a matrix in my first semester, then AVL trees and design patterns.",
        "In 2023 I joined **Corejur** as an intern, automating processes for legal teams. There I learned to model workflows in **BPMN**, move rules into **DMN** and run it all on **Camunda**, with JSF/PrimeFaces screens and Python integrations. Today I'm a **software developer** on the same team, and I also build AI tools that speed up our work.",
        'Our capstone projects grew into real systems: a car rental, environmental crime reports, an online store and lunchbox delivery routed as a traveling salesman problem. After hours I keep building: a digital menu, a document generator, a sewing studio manager, a multi-tenant base and Minecraft Bedrock addons.',
    ],
)

MODO_CAP = ('Escolha o seu e eu te mostro o que interessa.', "Pick yours and I'll show you what matters.")

# cada modo: título, subtítulo, corpo em markdown
MODOS = [
    (('Sobrevivência', 'Survival'), ('sou recrutador(a) · o essencial', "I'm a recruiter · the essentials"), (
        '''#### Agora
- Desenvolvedor de software na **Corejur** desde set/2023 (entrei como estagiário). Automatizo processos da área jurídica: fluxos em BPMN, regras em DMN no Camunda, código em Java, Groovy e Python e telas em JSF/PrimeFaces.
- Coloco APIs de IA (OpenAI, Gemini, Claude) no meio do fluxo para ler documentos e tirar trabalho repetitivo das equipes.

#### Fora do trabalho
- Sistemas completos: **Angular** ou **React** no front, **Spring Boot**, **FastAPI** ou **Node.js** no back, **MongoDB**, **PostgreSQL** ou **MySQL** nos dados.
- Já integrei várias APIs do Google (login, Calendar, Classroom e Maps), APIs de imagem, envio de e-mail, armazenamento de arquivos e IA que lê documentos.

#### Formação
- Bacharelado em Engenharia de Software, SENAI FATESG (2022-2025).
- 3º lugar no 1º Ideathon da FATESG (2024), com IA na otimização de processos industriais.

#### Contato
- LinkedIn ou e-mail, nos botões lá em cima.''',
        '''#### Now
- Software developer at **Corejur** since Sep 2023 (I started as an intern). I automate processes for legal teams: workflows in BPMN, rules in DMN on Camunda, code in Java, Groovy and Python, and JSF/PrimeFaces screens.
- I put AI APIs (OpenAI, Gemini, Claude) inside the workflow to read documents and take repetitive work off people.

#### After hours
- Full systems: **Angular** or **React** on the front, **Spring Boot**, **FastAPI** or **Node.js** on the back, **MongoDB**, **PostgreSQL** or **MySQL** for data.
- I've integrated several Google APIs (sign-in, Calendar, Classroom and Maps), image APIs, email sending, file storage and AI that reads documents.

#### Education
- B.Sc. in Software Engineering, SENAI FATESG (2022-2025).
- 3rd place at FATESG's 1st Ideathon (2024), using AI to optimize industrial processes.

#### Contact
- LinkedIn or email, buttons at the top.''')),
    (('Criativo', 'Creative'), ('sou dev · me mostra código', "I'm a dev · show me code"), (
        f'''Os repositórios abertos que valem a leitura, e o que tem de interessante em cada um:

- **[Paleta 16 cores]({gh('camunda-modeler-plugin-16-colors')})** · plugin do Camunda Modeler que troca a paleta do pincel do bpmn-js sem mudar o jeito de clicar.
- **[Jukebox Bedrock]({gh('bedrock-custom-jukebox')})** · addon feito com a Script API do Minecraft: você grava o disco e ele toca na jukebox.
- **[Alinhave]({gh('Alinhave')})** · Angular e FastAPI preenchendo modelos do Office.
- **[FinancIA]({gh('FinancIA')})** · o Gemini lê o print do extrato e devolve os gastos já separados.
- **[Marmita]({gh('Marmita_Back')})** · a rota de entrega é um caixeiro-viajante resolvido pelo vizinho mais próximo, com até 12 marmitas por viagem.
- **[Este perfil]({REPO})** · os desenhos são SVG gerados por um script em Python, e o GitHub Actions atualiza o céu, a atividade e as linguagens.''',
        f'''The open repos worth reading, and what's interesting in each:

- **[16-color palette]({gh('camunda-modeler-plugin-16-colors')})** · a Camunda Modeler plugin that swaps the bpmn-js brush palette without changing how you click.
- **[Jukebox Bedrock]({gh('bedrock-custom-jukebox')})** · an addon built on Minecraft's Script API: burn a disc and play it on the jukebox.
- **[Alinhave]({gh('Alinhave')})** · Angular and FastAPI filling in Office templates.
- **[FinancIA]({gh('FinancIA')})** · Gemini reads a bank statement screenshot and returns the spending already sorted.
- **[Marmita]({gh('Marmita_Back')})** · the delivery route is a traveling salesman problem solved with nearest neighbor, up to 12 lunchboxes per trip.
- **[This profile]({REPO})** · the drawings are SVGs generated by a Python script, and GitHub Actions updates the sky, the activity and the languages.''')),
    (('Multijogador', 'Multiplayer'), ('tenho um projeto · vamos construir junto', "I have a project · let's build it"), (
        '''Se o seu problema parece com um destes, eu já resolvi algo parecido:

- **Processo que vive em planilha e e-mail** · vira fluxo no Camunda, com etapas, prazos e regras. É o que eu faço todo dia na Corejur.
- **Documento que alguém preenche na mão** · vira modelo do Office que se preenche sozinho, como no Alinhave.
- **Dado preso em print ou PDF** · a IA lê e organiza, como no FinancIA.
- **Negócio pequeno sem sistema** · gestão sob medida, como o Macarola para ateliês ou a planilha que montei para barbearias.
- **Ideia de addon para o Minecraft Bedrock** · já fiz o da jukebox, com a Script API.

Me chama no LinkedIn contando o problema.''',
        '''If your problem looks like one of these, I've solved something close:

- **A process living in spreadsheets and email** · becomes a Camunda workflow with steps, deadlines and rules. That's my day job at Corejur.
- **A document someone fills in by hand** · becomes an Office template that fills itself in, like in Alinhave.
- **Data stuck in a screenshot or PDF** · AI reads and sorts it, like in FinancIA.
- **A small business with no system** · a custom manager, like Macarola for sewing studios or the spreadsheet I built for barbershops.
- **A Minecraft Bedrock addon idea** · I've built the jukebox one with the Script API.

Message me on LinkedIn with the problem.''')),
]

ABERTO = (('aberto', 'open'), 'verde')

# cartões: id do ícone, nome, texto, tags, selo (texto, cor), repositório (None = sem link)
PROJETOS = [
    dict(id='tavola', nome=('Tavola', 'Tavola'), txt=('Cardápio digital por QR Code para restaurantes.', 'QR code digital menu for restaurants.'),
         tags='Angular · FastAPI · MongoDB', selo=(('em breve', 'coming soon'), None), repo=None),
    dict(id='alinhave', nome=('Alinhave', 'Alinhave'), txt=('Gera documentos prontos a partir de modelos do Office.', 'Generates ready documents from Office templates.'),
         tags='Angular · FastAPI · Beanie', selo=ABERTO, repo='Alinhave'),
    dict(id='jukebox', nome=('Jukebox Bedrock', 'Jukebox Bedrock'), txt=('Addon de Minecraft: grave discos e toque na sua jukebox.', 'Minecraft addon: burn your own discs and play them.'),
         tags='Script API · JavaScript · Python', selo=ABERTO, repo='bedrock-custom-jukebox'),
    dict(id='macarola', nome=('Macarola', 'Macarola'), txt=('Gestão para ateliês, com IA que ajuda a precificar.', 'Management for sewing studios, with AI pricing help.'),
         tags='Angular · Spring Boot · Gemini', selo=None, repo=None),
    dict(id='kineo', nome=('Kineo', 'Kineo'), txt=('Base multi-inquilino para montar sistemas de gestão.', 'Multi-tenant base for building management systems.'),
         tags='React · TypeScript · Tailwind', selo=None, repo=None),
    dict(id='lock', nome=('???', '???'), txt=('Ainda não posso contar.', "Can't tell you yet."), tags='· · ·', selo=None, repo=None, lock=True),
]

PI = (('PI · {a}', 'capstone · {a}'), 'azul')
AULA = (('aula · {a}', 'class · {a}'), None)

FACULDADE_CAP = ('Da Engenharia de Software: do primeiro projeto, um jogo da velha, até os projetos integradores (PI), feitos em grupo.',
                 'From my Software Engineering degree: from my first project, a tic-tac-toe game, to the capstone projects (PI), built as a team.')

FACULDADE = [
    dict(id='velha', nome=('Dev-Elha', 'Dev-Elha'), txt=('Meu primeiro projeto: um jogo da velha em Java, feito com matrizes.', 'My first project: a tic-tac-toe game in Java, built with matrices.'),
         tags='Java', selo=(('1º projeto · 2022', 'first project · 2022'), 'verde'), repo='Dev-Elha'),
    dict(id='carro', nome=('LocaGym', 'LocaGym'), txt=('Locadora de carros para desktop: marcas, modelos, categorias e acessórios, com foto de cada carro.', 'Desktop car rental: brands, models, categories and accessories, with a photo of each car.'),
         tags='Java · Swing', selo=PI, ano='2022', repo=None),
    dict(id='arvore', nome=('Dicionário AVL', 'AVL dictionary'), txt=('Árvore AVL aplicada a um dicionário, em estruturas de dados.', 'An AVL tree applied to a dictionary, for data structures class.'),
         tags='Java', selo=AULA, ano='2023', repo='AsArveresSomosNozes'),
    dict(id='pangolim', nome=('Pangolinux', 'Pangolinux'), txt=('Denúncia de crimes ambientais: cadastro com local e fotos, protocolo e acompanhamento pelos analistas.', 'Environmental crime reports: location and photos, a tracking number and follow-up by analysts.'),
         tags='Java · HTML', selo=PI, ano='2023', repo=None),
    dict(id='carrinho', nome=('KarlMarket', 'KarlMarket'), txt=('E-commerce em que tudo é de graça para quem contribui com trabalho.', 'An online store where everything is free for those who contribute work.'),
         tags='Angular · Spring Boot · TypeScript', selo=PI, ano='2024', repo='KarlMarket_Front'),
    dict(id='grafico', nome=('Controle financeiro', 'Finance tracker'), txt=('Lançamentos, metas e relatórios: API em Java e tela em Angular com PrimeNG.', 'Entries, goals and reports: a Java API with an Angular and PrimeNG front end.'),
         tags='Angular · PrimeNG · Java', selo=AULA, ano='2024', repo='Angular---WEB-Controle-Financeiro'),
    dict(id='marmita', nome=('Marmita', 'Marmita'), txt=('Entrega de marmitas com a rota resolvida como caixeiro-viajante: até 12 por viagem, entre 10h e 14h.', 'Lunchbox delivery routed as a traveling salesman problem: up to 12 per trip, between 10am and 2pm.'),
         tags='Angular · Spring · PostgreSQL · JWT', selo=PI, ano='2024-25', repo='Marmita_Back'),
    dict(id='calc', nome=('Calculadora financeira', 'Finance calculator'), txt=('Valor presente e futuro com juros compostos, para Engenharia Econômica.', 'Present and future value with compound interest, for Engineering Economics.'),
         tags='Python', selo=AULA, ano='2025', repo='calculadora-financeira-python'),
    dict(id='lupa', nome=('Identificador de habilidades', 'Skill finder'), txt=('NLP que encontra competências num texto, para Tecnologias Emergentes.', 'NLP that finds skills in a piece of text, for Emerging Technologies.'),
         tags='Python · NLP', selo=AULA, ano='2025', repo='nlp-identificador-habilidades'),
]

CODIGO_ABERTO = [
    dict(id='paleta', nome=('Paleta 16 cores', '16-color palette'), txt=('Plugin do Camunda Modeler: 16 cores no pincel em vez de 6.', 'Camunda Modeler plugin: 16 brush colors instead of 6.'),
         tags='bpmn-js · JavaScript', selo=None, repo='camunda-modeler-plugin-16-colors'),
    dict(id='moeda', nome=('FinancIA', 'FinancIA'), txt=('Lê o print do extrato bancário com Gemini e organiza seus gastos.', 'Reads bank statement screenshots with Gemini and sorts your spending.'),
         tags='Angular · Node.js · FastAPI · MongoDB', selo=None, repo='FinancIA'),
    dict(id='tesoura', nome=('Planilha de barbearia', 'Barbershop sheet'), txt=('Gera a planilha financeira do mês, com abas por dia e cálculo de lucro.', 'Builds the monthly finance spreadsheet, with daily tabs and profit math.'),
         tags='Python · OpenPyXL', selo=None, repo='barber-sheet-generator'),
    dict(id='palco', nome=('Palco Bedrock', 'Bedrock stage'), txt=('Fotografa e testa animações e partículas de addons sem abrir o Minecraft.', 'Photographs and tests addon animations and particles without opening Minecraft.'),
         tags='Node.js · Three.js · Playwright', selo=(('novo', 'new'), 'verde'), repo='bedrock-palco'),
    dict(id='mobs', nome=('Mobs 3D', '3D mobs'), txt=('44 mobs para Minecraft Bedrock, com modelo, pintura e animações feitos em código.', '44 mobs for Minecraft Bedrock, with models, textures and animations made in code.'),
         tags='Python · 3D', selo=(('novo', 'new'), 'verde'), repo='bedrock-mobs'),
    dict(id='pato', nome=('Bichos', 'Critters'), txt=('Addon de Minecraft com patos, gansos, ovos de ouro e um pato de cartola.', 'Minecraft addon with ducks, geese, golden eggs and a top-hat duck.'),
         tags='Python · Minecraft Bedrock', selo=(('novo', 'new'), 'verde'), repo='bedrock-bichos'),
    dict(id='rosto', nome=('Verificação facial', 'Face verification'), txt=('Compara dois rostos pela distância entre vetores.', 'Compares two faces by the distance between vectors.'),
         tags='Python · OpenCV · dlib', selo=None, repo='verificacao-facial'),
    dict(id='olho', nome=('Contagem com YOLO', 'YOLO counter'), txt=('Detecta e conta pessoas, cães e gatos em foto e vídeo.', 'Detects and counts people, dogs and cats in photos and video.'),
         tags='Python · YOLOv8', selo=None, repo='atividade-tecnologias-emergentes-yolo'),
    dict(id='balao', nome=('Mestre dos Games', 'Game Master bot'), txt=('Chatbot que só fala de videogame, feito com a API do Gemini.', 'A chatbot that only talks about video games, built on the Gemini API.'),
         tags='Python · Gemini', selo=None, repo='chatbot-especialista-em-games-gemini'),
    dict(id='janela', nome=('Meu portfólio', 'My portfolio'), txt=('Página única em português e inglês, com experiência e projetos. Está no ar.', 'Single page in Portuguese and English, with experience and projects. It is live.'),
         tags='Angular · TypeScript · Sass', selo=None, repo='meu-portifolio-angular'),
    dict(id='lista', nome=('Lista de tarefas', 'To-do list'), txt=('Pendentes e concluídas, com filtros, guardadas no navegador.', 'Pending and done tasks, with filters, saved in the browser.'),
         tags='Angular · Sass · SweetAlert2', selo=None, repo='lista-de-tarefas-angular'),
    dict(id='pecas', nome=('Padrões de projeto', 'Design patterns'), txt=('Singleton, Adapter, Iterator e outros, implementados em Java.', 'Singleton, Adapter, Iterator and others, implemented in Java.'),
         tags='Java', selo=None, repo='Padroes-de-projeto-java'),
]

MAIS_NO_BAU = [
    (('Spring e Angular Segurança', 'Spring & Angular Security'), ('papéis de acesso com Spring Security e guards', 'role-based access with Spring Security and guards'),
     ['SpringSeguranca', 'AngularSeguranca']),
    (('API de controle financeiro', 'Finance tracker API'), ('o back do controle financeiro, em Spring Boot com JPA', 'the finance tracker back end, in Spring Boot with JPA'),
     ['N1---Constru-o-de-Software---API-Controle-Financeiro']),
    (('MongoDB Atlas com Python', 'MongoDB Atlas with Python'), ('conexão e análise com Pandas', 'connection and analysis with Pandas'), ['mongo-atlas-python']),
    (('Aprendizado Angular, TypeScript e JavaScript', 'Learning Angular, TypeScript and JavaScript'), ('anotações e exemplos', 'notes and examples'),
     ['Aprendizado-angular', 'Aprendizado-typescript', 'Aprendizado-javascript']),
]

INVENTARIO_CAP = ('Na barra de baixo, o que eu uso todo dia. No baú, tudo o que já usei: linguagens, frameworks, bancos, IA e APIs.',
                  "The bottom bar is what I use every day. The chest holds everything else I've used: languages, frameworks, databases, AI and APIs.")

# item: nome, categoria (pt, en), fonte, referência, inverter cor
# fontes: sk = skillicons.dev, sim = simpleicons, lobe = lobehub, dev = devicon, des = desenho próprio


def _i(nome, cat, fonte, ref, inv=False):
    return dict(nome=nome, cat=cat, fonte=fonte, ref=ref, inv=inv)


_LING, _FRONT, _BACK, _DADOS = ('linguagem', 'language'), ('front', 'front end'), ('back', 'back end'), ('dados', 'data')
_FERR, _PROC, _TESTE, _IA = ('ferramenta', 'tool'), ('processos', 'processes'), ('teste', 'testing'), ('IA', 'AI')

NA_MAO = [
    _i('Java', _LING, 'sk', 'java'), _i('Camunda', _PROC, 'sim', 'camunda'), _i('PrimeFaces / JSF', _FRONT, 'sim', 'primefaces/ffffff'),
    _i('Python', _LING, 'sk', 'py'), _i('Angular', _FRONT, 'sk', 'angular'), _i('TypeScript', _LING, 'sk', 'ts'),
    _i('Spring Boot', _BACK, 'sk', 'spring'), _i('FastAPI', _BACK, 'sk', 'fastapi'), _i('Git', _FERR, 'sk', 'git'),
]
BAU = [
    _i('JavaScript', _LING, 'sk', 'js'), _i('HTML', _FRONT, 'sk', 'html'), _i('CSS', _FRONT, 'sk', 'css'), _i('Sass', _FRONT, 'sk', 'sass'),
    _i('React', _FRONT, 'sk', 'react'), _i('Tailwind', _FRONT, 'sk', 'tailwind'), _i('RxJS', _FRONT, 'sk', 'rxjs'), _i('Vite', _FRONT, 'sk', 'vite'),
    _i('React Query', _FRONT, 'sim', 'reactquery'),
    _i('PrimeNG', _FRONT, 'sim', 'primeng'), _i('Angular Material', _FRONT, 'dev', 'angularmaterial/angularmaterial-original.svg'),
    _i('NG-ZORRO (Ant Design)', _FRONT, 'sim', 'antdesign'), _i('Bootstrap', _FRONT, 'sk', 'bootstrap'), _i('Chart.js', _FRONT, 'sim', 'chartdotjs'),
    _i('Leaflet', _FRONT, 'sim', 'leaflet'), _i('Three.js', _FRONT, 'sk', 'threejs'), _i('i18next', _FRONT, 'sim', 'i18next'), _i('Thymeleaf', _FRONT, 'sim', 'thymeleaf'),
    _i('Node.js', _BACK, 'sk', 'nodejs'), _i('Express', _BACK, 'sk', 'express'), _i('Fastify', _BACK, 'sim', 'fastify/ffffff'),
    _i('Prisma', _BACK, 'sim', 'prisma/ffffff'), _i('Hibernate / JPA', _BACK, 'sk', 'hibernate'), _i('Spring Security', _BACK, 'sim', 'springsecurity'),
    _i('JWT', _BACK, 'sim', 'jsonwebtokens/ffffff'), _i('Maven', _BACK, 'sk', 'maven'), _i('Groovy', _LING, 'sim', 'apachegroovy/ffffff'),
    _i('MongoDB', _DADOS, 'sk', 'mongodb'), _i('PostgreSQL', _DADOS, 'sk', 'postgres'), _i('MySQL', _DADOS, 'sk', 'mysql'), _i('SQL', _DADOS, 'des', 'sql'),
    _i('Redis', _DADOS, 'sk', 'redis'), _i('BullMQ', _DADOS, 'des', 'fila'), _i('H2', _DADOS, 'sim', 'h2database/ffffff'), _i('Mongoose', _DADOS, 'sim', 'mongoose/ffffff'), _i('Pydantic', _DADOS, 'sim', 'pydantic'), _i('Zod', _DADOS, 'sim', 'zod'),
    _i('Pandas', _DADOS, 'sim', 'pandas/ffffff'),
    _i('BPMN', _PROC, 'des', 'bpmn'), _i('DMN', _PROC, 'des', 'dmn'), _i('bpmn-js', _PROC, 'des', 'bpmnjs'), _i('Swagger', _FERR, 'sim', 'swagger'), _i('Postman', _FERR, 'sk', 'postman'),
    _i('Docker', _FERR, 'sk', 'docker'), _i('Kubernetes', _FERR, 'sk', 'kubernetes'), _i('Nginx', _FERR, 'sk', 'nginx'), _i('GitHub', _FERR, 'sk', 'github'),
    _i('npm', _FERR, 'sim', 'npm'), _i('Webpack', _FERR, 'sk', 'webpack'), _i('FFmpeg', _FERR, 'sim', 'ffmpeg'), _i('Puppeteer', ('teste e automação', 'testing and automation'), 'sim', 'puppeteer'),
    _i('Playwright', ('teste e automação', 'testing and automation'), 'dev', 'playwright/playwright-original.svg'), _i('Vitest', _TESTE, 'sk', 'vitest'),
    _i('Jest', _TESTE, 'sk', 'jest'),
    _i('JUnit', _TESTE, 'sim', 'junit5'), _i('Mockito', _TESTE, 'des', 'mockito'), _i('pytest', _TESTE, 'sim', 'pytest'),
    _i('OpenAI', _IA, 'lobe', 'openai.svg', True), _i('Gemini', _IA, 'lobe', 'gemini-color.svg'), _i('Claude', _IA, 'lobe', 'claude-color.svg'), _i('Claude Code', _IA, 'lobe', 'claudecode-color.svg'),
    _i('Vertex AI', _IA, 'lobe', 'vertexai-color.svg'), _i('Mistral', _IA, 'lobe', 'mistral-color.svg'), _i('Groq', _IA, 'lobe', 'groq.svg', True),
    _i('LangChain', _IA, 'sim', 'langchain/ffffff'), _i('LangSmith', _IA, 'lobe', 'langsmith.svg', True), _i('FLUX', ('IA · imagem', 'AI · image'), 'lobe', 'flux.svg', True),
    _i('OpenCV', ('IA · visão', 'AI · vision'), 'sk', 'opencv'), _i('YOLO', ('IA · visão', 'AI · vision'), 'sim', 'ultralytics/ffffff'), _i('NumPy', _DADOS, 'sim', 'numpy/ffffff'),
    _i('Google OAuth', ('API · login', 'API · sign-in'), 'sim', 'google'), _i('Google Calendar', ('API · agenda', 'API · calendar'), 'sim', 'googlecalendar'),
    _i('Google Classroom', ('API · sala de aula', 'API · classroom'), 'sim', 'googleclassroom'), _i('Google Maps', ('API · mapas', 'API · maps'), 'sim', 'googlemaps'),
    _i(('APIs de imagem', 'Image APIs'), ('API · imagem', 'API · image'), 'des', 'imagem'), _i('reCAPTCHA', ('API · anti-robô', 'API · bot check'), 'des', 'recaptcha'),
    _i('Cloudflare R2', ('API · arquivos (S3)', 'API · file storage (S3)'), 'sim', 'cloudflare'), _i('Resend', ('API · e-mail', 'API · email'), 'sim', 'resend/ffffff'), _i('SendGrid', ('API · e-mail', 'API · email'), 'des', 'email'),
    _i('Stripe', ('API · pagamento', 'API · payments'), 'sim', 'stripe'),
    _i('GitHub Actions', _FERR, 'sim', 'githubactions'),
]

TRABALHO_CAP = ('Meu fluxo de verdade, em BPMN: do pedido até a produção, com a volta da homologação. O pulso de redstone é o token; quando chega no fim, a lâmpada acende.',
                'My real workflow in BPMN: from request to production, including the staging loop. The redstone pulse is the token; when it reaches the end, the lamp lights up.')
DMN_TEXTO = (
    ['**E as regras?** Viram receita. Uma tabela DMN é uma mesa de trabalho: você coloca as entradas e sai a decisão. Esta, de exemplo, decide **onde uma regra deve morar**.',
     'Regra que o negócio muda toda semana vai para DMN, no Camunda. Regra que a TI ajusta vai para configuração. Regra que quase nunca muda fica no código, com teste.'],
    ['**And the rules?** They become recipes. A DMN table is a crafting table: put the inputs in and the decision comes out. This one, as an example, decides **where a rule should live**.',
     'Rules the business changes every week go to DMN, on Camunda. Rules IT tweaks go to configuration. Rules that almost never change stay in code, with tests.'],
)

MINA_CAP = ('Clique numa coluna para minerar o bloco de cima. Pode sair carvão, ferro, ouro ou diamante, e quem acha o diamante recomeça o mundo. '
            'O clique abre uma issue pronta: é só enviar (precisa estar logado no GitHub) e em alguns segundos o bloco quebra aqui.',
            'Click a column to mine its top block. You might get coal, iron, gold or a diamond, and whoever finds the diamond resets the world. '
            'The click opens a ready-made issue: just submit it (you need to be signed in to GitHub) and the block breaks here a few seconds later.')
# a issue que cada coluna abre: título (lido pelo gerador/minerar.py) e corpo
MINA_ISSUE = (
    ('mina: minerar coluna {n}',
     'É só clicar em **Create**. O perfil quebra o bloco de cima da coluna {n}, responde aqui com o que você achou e fecha esta issue sozinho.'),
    ('mine: dig column {n}',
     'Just click **Create**. The profile breaks the top block of column {n}, replies here with what you found and closes this issue on its own.'),
)
CONTADOR_ROTULO = ('visitas', 'visits')

LINGUAGENS_CAP = ('Quanto de código de cada linguagem existe nos meus repositórios públicos, contado pelo GitHub e atualizado todo dia.',
                  'How much code in each language lives in my public repositories, as counted by GitHub and updated daily.')

# repositórios fora da conta de linguagens
IGNORAR_REPOS = {
    'verificacao-facial',  # tem o ambiente virtual do Python versionado: milhões de linhas que não são minhas
    USUARIO,  # este repositório: o código do gerador não é projeto, é a máquina do perfil
}
IGNORAR_LINGUAGENS = {'PowerShell', 'Batchfile', 'Shell', 'Dockerfile', 'Makefile', 'Procfile'}
