from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt


ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "TCC_LocuBikes_Jhonatan_Pinheiro_Lima_Palmeira.docx"
AUTHOR = "Jhonatan Pinheiro Lima Palmeira"
TITLE = (
    "LOCUBIKES: DESENVOLVIMENTO DE UMA PLATAFORMA WEB PROGRESSIVA "
    "PARA LOCAÇÃO DE BICICLETAS E GESTÃO DE FROTAS"
)


def page(section, heading, paragraphs, bullets=None, table=None, figure=None):
    return {
        "section": section,
        "heading": heading,
        "paragraphs": paragraphs,
        "bullets": bullets or [],
        "table": table,
        "figure": figure,
    }


PAGES = [
    page("1 INTRODUÇÃO", "1.1 Apresentação do tema", [
        "A digitalização de serviços urbanos permite que operações antes dependentes de atendimento presencial sejam organizadas em plataformas acessíveis por computador e celular. No aluguel de bicicletas, a jornada reúne descoberta de veículos, consulta de disponibilidade, reserva, pagamento, retirada e devolução. A LocuBikes foi desenvolvida como uma aplicação web progressiva para demonstrar essa jornada e apoiar, em uma mesma solução, a experiência do ciclista e a administração de uma frota.",
        "Este trabalho apresenta a concepção técnica do sistema existente no repositório LocuBikes. A análise percorre interface, API, regras de negócio, persistência, testes e implantação (LOCUBIKES, 2026). As funcionalidades financeiras descritas são simulações de fluxo; não se afirma que haja integração de produção com instituição financeira, adquirente ou serviço de leitura física de QR Code."
    ]),
    page("1 INTRODUÇÃO", "1.2 Contexto de mobilidade", [
        "A bicicleta pode atender deslocamentos curtos, lazer e atividades profissionais, mas seu uso compartilhado requer coordenação de ativos dispersos e informação clara sobre disponibilidade. Um sistema digital pode reduzir etapas operacionais ao reunir catálogo, mapa, identificação do veículo e registro da locação. A solução precisa também considerar estados distintos: bicicleta disponível, alugada ou em manutenção; reserva pendente ou concluída; pagamento pendente, pago ou estornado.",
        "A LocuBikes traduz esse domínio em uma aplicação que combina vitrine de bicicletas, mapa com estações, reserva por hora ou dia, início de corrida por código e visão empresarial. O projeto é uma demonstração de software full-stack, não uma avaliação de impacto de mobilidade urbana. Não foram coletados dados de campo, medições de tráfego nem resultados de operação comercial."
    ]),
    page("1 INTRODUÇÃO", "1.3 Organização do trabalho", [
        "O documento segue uma organização progressiva. Primeiro apresenta problema, objetivos, escopo e método. Em seguida, descreve conceitos e requisitos, antes de detalhar arquitetura, componentes, API, regras de negócio, testes existentes e implantação. Por fim, discute privacidade, segurança, acessibilidade, limitações e possibilidades de evolução.",
        "A estrutura prioriza evidências verificáveis no código e na documentação do repositório. Quando um comportamento é demonstrativo, isso é indicado. Quando uma decisão depende de validação institucional, comercial ou de infraestrutura, ela é apresentada como recomendação e não como funcionalidade já entregue."
    ]),
    page("2 CONTEXTO E PROBLEMA", "2.1 Situação-problema", [
        "Uma operação de aluguel precisa responder a perguntas do cliente — quais bicicletas existem, onde estão, quanto custam e como iniciar ou encerrar uma locação — e a perguntas administrativas — quais ativos estão disponíveis, quais reservas aguardam ação e quais transações foram registradas. Manter essas informações em canais isolados aumenta o risco de inconsistência e torna a experiência fragmentada.",
        "O problema abordado é a ausência de uma interface única para demonstrar a jornada digital de locação e os controles básicos de frota. A LocuBikes oferece um protótipo integrado que conecta a experiência pública e o painel empresarial por uma API HTTP. O estudo não presume que a aplicação substitua sistemas contábeis, gestão de manutenção, logística de campo ou plataformas de pagamento."
    ]),
    page("2 CONTEXTO E PROBLEMA", "2.2 Usuários e necessidades", [
        "O sistema considera dois perfis principais. O cliente precisa localizar uma bicicleta, comparar categorias, estimar custos, registrar uma reserva, consultar seu histórico e acompanhar a carteira ou assinatura. A empresa precisa cadastrar e atualizar bicicletas, acompanhar reservas e consultar informações financeiras agregadas. A distinção de perfis orienta tanto a navegação quanto o acesso às rotas protegidas.",
        "Essas necessidades foram traduzidas em funcionalidades observáveis no código: mapa e catálogo públicos; modais de reserva e desbloqueio; carteira, passes e histórico; login corporativo; gestão de frota, reservas e pagamentos. O projeto mantém dados de demonstração e não dispõe de pesquisa formal com usuários, por isso os perfis representam requisitos de produto assumidos, não resultados de entrevistas."
    ]),
    page("2 CONTEXTO E PROBLEMA", "2.3 Delimitação e premissas", [
        "A análise cobre o estado atual do repositório: aplicação React com TypeScript, servidor Express, armazenamento local em arquivo JSON, testes unitários de utilitários e configurações de implantação. São considerados fluxos visíveis e regras implementadas em funções compartilhadas. O documento não atribui à solução capacidades que dependam de hardware, serviços externos ou infraestrutura não presentes no código.",
        "Entre as premissas estão estações e bicicletas de demonstração, coordenadas predefinidas, dados comerciais ilustrativos e meios de pagamento simulados. A localização do usuário pode apoiar ordenação por distância, mas a interface não comprova disponibilidade física em tempo real. O escopo acadêmico é descritivo e propositivo; não há alegação de certificação, auditoria de segurança ou operação em escala."
    ]),
    page("3 OBJETIVOS E MÉTODO", "3.1 Objetivo geral", [
        "Descrever e avaliar tecnicamente a aplicação LocuBikes como protótipo full-stack para aluguel de bicicletas e gestão de frota, identificando seus componentes, regras de negócio, fluxos, verificações automatizadas e limitações, e organizando uma proposta de evolução coerente com o curso Técnico em Desenvolvimento de Sistemas.",
        "O objetivo é atendido por inspeção do código-fonte, mapeamento de funções e rotas, leitura dos testes existentes e comparação entre requisitos observáveis e implementação. A avaliação é documental: não equivale a teste de aceitação com clientes, avaliação de usabilidade com amostra representativa ou validação de uma implantação comercial."
    ]),
    page("3 OBJETIVOS E MÉTODO", "3.2 Objetivos específicos", [
        "Os objetivos específicos transformam a análise em tarefas verificáveis. Eles incluem caracterizar os perfis e fluxos, registrar requisitos funcionais e não funcionais, explicar a arquitetura cliente-servidor, mapear modelos de dados e rotas, descrever precificação e mobilidade, examinar os testes presentes e apontar riscos e melhorias.",
        "Cada objetivo se relaciona a evidências do repositório: componentes em `src/components`, orquestração em `src/App.tsx`, tipos em `src/types/bike.ts`, utilitários e testes em `src/utils`, comunicação HTTP em `src/api/client.ts` e regras persistentes em `server/store.ts`. Essa rastreabilidade evita apresentar a proposta como se fosse uma implementação futura já concluída."
    ], bullets=[
        "Identificar funcionalidades e limites do produto.",
        "Explicar decisões de arquitetura e persistência.",
        "Documentar cenários de teste e oportunidades de validação."
    ]),
    page("3 OBJETIVOS E MÉTODO", "3.3 Escopo funcional", [
        "O escopo funcional inclui catálogo, mapa e estações; filtros por categoria; reservas por hora ou dia; validação de formulário; cálculo de valores e descontos; pagamentos ilustrativos por PIX, carteira, cartão e NuPay; planos de assinatura; desbloqueio por código de bicicleta; histórico de corridas; e administração de frota.",
        "A experiência também contempla instalação como PWA, indicação de estado offline e interface adaptável a diferentes tamanhos de tela. O painel empresarial exige autenticação para operações de administração selecionadas. O escopo não inclui telemetria de bicicletas, leitura automática de QR pela câmera em todas as plataformas, emissão fiscal, conciliação bancária, geofencing ou integração real com provedores de pagamento."
    ]),
    page("3 OBJETIVOS E MÉTODO", "3.4 Método de desenvolvimento", [
        "A análise adota estudo de caso técnico e inspeção documental. O procedimento consiste em reconhecer a estrutura do projeto; relacionar módulos do cliente e do servidor; identificar tipos, estados e contratos; ler funções de cálculo e validação; examinar casos de teste; e comparar a documentação do README com o código disponível (LOCUBIKES, 2026).",
        "Para uma equipe de desenvolvimento, esse método pode ser complementado por ciclos iterativos: priorização do backlog, implementação de uma fatia vertical, revisão de código, execução automatizada e demonstração. O repositório contém testes de funções de preço e mobilidade, mas não evidencia pipeline de integração contínua nem conjunto automatizado de testes de interface ou API."
    ]),
    page("3 OBJETIVOS E MÉTODO", "3.5 Critérios de análise", [
        "A análise considera rastreabilidade, coerência de tipos, separação de responsabilidades, cobertura de regras críticas, tratamento de falhas, clareza dos limites do protótipo e possibilidade de implantação. Um recurso é descrito como implementado quando há evidência no código; comportamento que depende de serviço não configurado é descrito como simulação ou possibilidade.",
        "A qualidade não é reduzida a uma nota numérica. O trabalho identifica evidências favoráveis, como funções puras com testes, e pontos que pedem validação adicional, como persistência em arquivo, cobertura de API, autenticação de demonstração e requisitos de privacidade. Essas observações são recomendações de engenharia, não laudo de conformidade."
    ]),
    page("4 FUNDAMENTAÇÃO TEÓRICA", "4.1 Aplicações web cliente-servidor", [
        "Em uma arquitetura cliente-servidor, o navegador apresenta a interface e envia solicitações a um serviço que executa regras e responde com dados. A separação permite que componentes visuais se concentrem na interação, enquanto o servidor centraliza operações de estado. Na LocuBikes, o cliente React consome endpoints Express por meio de funções tipadas de acesso HTTP.",
        "A comunicação é baseada em JSON e métodos HTTP como GET, POST, PATCH e DELETE. Respostas de erro usam códigos de status e mensagens que o cliente transforma em exceções. Essa convenção organiza o contrato, mas um sistema de produção ainda exigiria documentação formal da API, validação uniforme de entrada, versionamento e políticas consistentes de autorização."
    ]),
    page("4 FUNDAMENTAÇÃO TEÓRICA", "4.2 Interface baseada em componentes", [
        "React organiza interfaces como componentes que recebem propriedades e representam partes reutilizáveis da tela. O estado local e os efeitos permitem responder a eventos e sincronizar dados com serviços. A LocuBikes utiliza componentes dedicados para mapa, loja, reserva, carteira, login, frota e histórico, enquanto `App.tsx` coordena dados carregados e seção ativa (META, 2026).",
        "TypeScript acrescenta tipos estáticos ao JavaScript e descreve categorias de bicicleta, locações, pagamentos, estações e contas (MICROSOFT, 2026). Os tipos compartilhados favorecem consistência entre interface e servidor, embora não substituam validação em tempo de execução: dados recebidos pela rede continuam sendo entrada externa e devem ser verificados no servidor."
    ]),
    page("4 FUNDAMENTAÇÃO TEÓRICA", "4.3 Aplicação web progressiva", [
        "Uma aplicação web progressiva combina tecnologias web com recursos que aproximam a experiência de um aplicativo instalável. Manifesto, ícones, service worker e estratégias de cache apoiam instalação e resiliência de recursos estáticos (MDN WEB DOCS, 2026). O projeto registra o service worker e configura manifesto com modo independente, orientação, cores e ícones para diferentes dispositivos."
        "A configuração Workbox faz pré-cache de ativos e define cache de rede para o estado público, com prazo e número de entradas limitados. Isso não transforma operações transacionais em funcionamento offline: reservar, pagar ou alterar a frota requer comunicação com o servidor. A interface indica indisponibilidade de rede, mas a consistência de dados após reconexão precisa ser tratada por desenho específico."
    ]),
    page("4 FUNDAMENTAÇÃO TEÓRICA", "4.4 Geolocalização e cálculo de distância", [
        "A fórmula de Haversine estima a distância do grande círculo entre duas coordenadas geográficas, considerando a curvatura aproximada da Terra. O utilitário `haversineDistanceKm` aplica raio terrestre em quilômetros e arredonda o resultado. O sistema calcula distâncias a estações e usa velocidade média assumida para estimar minutos de caminhada.",
        "A estimativa é orientativa: não considera ruas, barreiras, inclinação, travessias, qualidade de calçada ou rotas reais. A ordenação por distância em linha reta ajuda a priorizar resultados, mas não substitui um serviço de navegação. Coordenadas de demonstração e limites da fórmula devem ser explicados ao usuário quando a funcionalidade for disponibilizada publicamente."
    ]),
    page("4 FUNDAMENTAÇÃO TEÓRICA", "4.5 Regras de negócio e cálculo monetário", [
        "Regras de negócio definem condições que não devem depender apenas da apresentação visual. A precificação da LocuBikes é concentrada em funções determinísticas que recebem tarifas, unidade de locação, duração, adicionais e meio de pagamento, retornando uma discriminação de subtotal, encargos e descontos.",
        "Valores monetários são arredondados para duas casas decimais. O código aplica desconto de locação diária longa a partir de três dias e desconto ilustrativo para PIX. Corridas por minuto incluem taxa de desbloqueio no modo por tempo; a assinatura pode incluir minutos gratuitos e abatimento sobre minutos excedentes. Esses parâmetros representam regras do protótipo e precisam ser aprovados pelo responsável comercial antes de uso real."
    ]),
    page("4 FUNDAMENTAÇÃO TEÓRICA", "4.6 PWA, disponibilidade e experiência", [
        "A experiência móvel é relevante para aluguel no local, em que o usuário pode estar próximo da bicicleta e utilizar uma tela pequena. Layout responsivo, instalação e estados de carregamento ou erro ajudam a reduzir atrito. A aplicação inclui botão de instalação contextual, tratamento de instruções para iOS e indicador de conectividade.",
        "Disponibilidade percebida não é sinônimo de disponibilidade operacional. O cache pode exibir uma resposta anterior, e o estado local precisa ser identificado como potencialmente desatualizado. Um produto de produção deveria exibir horário de sincronização, prevenir reservas duplicadas no servidor e definir como conflitos e operações pendentes são resolvidos."
    ]),
    page("5 REQUISITOS", "5.1 Requisitos funcionais do cliente", [
        "Os requisitos funcionais descrevem serviços observáveis oferecidos ao usuário. Na área pública, a aplicação deve listar bicicletas e estações, permitir filtrar categorias, exibir informações de tarifas, iniciar uma reserva, consultar reservas, registrar o desbloqueio por código e apresentar dados de corrida e conta.",
        "A conta ilustrativa reúne saldo, cartões salvos, assinatura ativa, corrida atual e histórico. A interface oferece formas de pagamento simuladas e detalhamento de valor. O sistema deve informar erros de formulário e não depender exclusivamente de placeholders para explicar dados obrigatórios. As rotas públicas e funções de domínio correspondentes aparecem no servidor e no cliente tipado."
    ], bullets=[
        "RF01: consultar catálogo, estações e disponibilidade registrada.",
        "RF02: calcular e apresentar o detalhamento da reserva.",
        "RF03: registrar início e encerramento de uma corrida de demonstração.",
        "RF04: consultar reservas e histórico associados à conta local."
    ]),
    page("5 REQUISITOS", "5.2 Requisitos funcionais empresariais", [
        "O perfil empresarial precisa acessar um painel restrito e obter o estado completo da frota, reservas e transações. A interface permite cadastrar, editar e remover bicicletas, além de atualizar atributos como categoria, quadro, tarifa, especificações e condição de uso. A gestão também acompanha locações e apresenta pagamentos.",
        "A API protege o estado empresarial e as operações de gestão selecionadas por token Bearer. O sistema usa estados explícitos para bicicleta e locação, o que permite que a interface apresente disponibilidade, locação e manutenção. Uma definição operacional de quem pode cancelar, concluir ou estornar cada operação deve ser formalizada antes de uma implantação real."
    ], bullets=[
        "RF05: autenticar operador da empresa.",
        "RF06: manter cadastro e condição das bicicletas.",
        "RF07: consultar reservas e transações administrativas."
    ]),
    page("5 REQUISITOS", "5.3 Requisitos não funcionais", [
        "Requisitos não funcionais definem atributos de qualidade e restrições. A aplicação pretende oferecer interface responsiva, mensagens compreensíveis, tipagem estática, modularidade, tempos de resposta adequados e instalação em navegadores compatíveis. O manifesto e o service worker documentam a intenção de entregar experiência progressiva.",
        "Esses atributos precisam de critérios mensuráveis para serem aceitos. Exemplos incluem largura mínima suportada, metas de carregamento em rede definida, navegação por teclado, contraste mínimo, disponibilidade do serviço e política de retenção de dados. O repositório não contém medições de desempenho, auditoria WCAG ou SLA, portanto tais metas são propostas de trabalho futuro."
    ]),
    page("5 REQUISITOS", "5.4 Regras e estados do domínio", [
        "Os tipos do domínio discriminam estados e categorias por uniões literais, reduzindo combinações inválidas em tempo de compilação. Bicicletas podem estar disponíveis, alugadas ou em manutenção; locações podem estar ativas, pendentes, concluídas ou canceladas; pagamentos podem estar pagos, pendentes ou estornados.",
        "A integridade depende também de transições coerentes. Uma bicicleta alugada não deveria ser disponibilizada para outra locação ao mesmo tempo; uma locação concluída não deveria ser concluída novamente; e um pagamento cancelado precisa ser tratado de forma consistente. O servidor aplica verificações em funções de negócio, enquanto testes de transição poderiam ampliar a confiança nessas invariantes."
    ]),
    page("5 REQUISITOS", "5.5 Validação de entradas", [
        "A validação reduz erros de preenchimento e estabelece formatos mínimos. As funções de preço verificam campos de nome, e-mail, telefone, CPF, data e duração; a validação de cartão verifica quantidade de dígitos, portador, mês/ano e CVV; o cadastro de bicicleta verifica código, modelo, marca, tarifas e especificações.",
        "As validações observadas são verificações sintáticas e de limites, não verificação de identidade nem autorização de pagamento. Uma aplicação real deve validar no servidor todos os dados recebidos, considerar regras de calendário, verificar dígitos verificadores de CPF se a coleta for justificada e evitar armazenar dados sensíveis de cartão. Mensagens devem ajudar a corrigir o campo sem revelar detalhes internos."
    ]),
    page("5 REQUISITOS", "5.6 Rastreabilidade de requisitos", [
        "A rastreabilidade conecta uma necessidade a módulos, rotas e testes. Por exemplo, calcular preço de reserva relaciona `BookingModal`, utilitário de precificação e testes unitários de desconto. O desbloqueio relaciona modal de QR, cliente HTTP, endpoint de corrida, interpretação do código e atualização do estado da conta.",
        "Manter uma matriz de rastreabilidade facilita localizar o impacto de mudanças e identificar requisitos sem evidência de verificação. A matriz deste trabalho é qualitativa e se baseia nos arquivos existentes; não substitui uma ferramenta de gestão de requisitos nem certifica que todos os cenários de interface foram validados."
    ], table=[
        ["Necessidade", "Módulo principal", "Evidência"],
        ["Consultar bicicletas", "Mapa / loja", "GET /api/public/state"],
        ["Calcular locação", "BookingModal", "pricing.ts + testes"],
        ["Gerir frota", "FleetManagerView", "Rotas /api/bikes"],
        ["Iniciar corrida", "QrUnlockModal", "POST /api/rides/unlock"],
    ]),
    page("6 ARQUITETURA E MODELAGEM", "6.1 Visão arquitetural", [
        "A solução adota uma arquitetura web em camadas. O navegador entrega componentes React e mantém estado de interface; o cliente HTTP centraliza chamadas tipadas; o servidor Express publica rotas, aplica autenticação em operações empresariais e delega regras a funções de domínio; o módulo de armazenamento lê e grava o estado em arquivo JSON.",
        "A organização é adequada a um protótipo de porte reduzido e simplifica a execução local. A persistência em arquivo não oferece, por si só, concorrência transacional, migrações, índices ou replicação. A arquitetura deve ser revista antes de crescimento de tráfego ou dependência de disponibilidade contínua."
    ], figure="architecture"),
    page("6 ARQUITETURA E MODELAGEM", "6.2 Fluxo de uma solicitação", [
        "Em uma consulta pública, o componente de interface chama uma função em `src/api/client.ts`, que emite uma requisição HTTP e interpreta a resposta JSON. O servidor Express seleciona a rota, consulta o estado pelo módulo `server/store.ts` e responde com dados ou erro. A interface atualiza a tela ou apresenta a falha.",
        "Em uma operação protegida, o cliente adiciona o token Bearer armazenado localmente; o middleware verifica a sessão antes de executar a rota empresarial. Separar essa lógica evita duplicar o cabeçalho em cada tela, mas o servidor continua sendo a autoridade de autorização. A presença de um token no navegador nunca deve ser tratada como prova suficiente sem verificação no servidor."
    ], figure="request"),
    page("6 ARQUITETURA E MODELAGEM", "6.3 Modelo conceitual", [
        "O modelo conceitual articula bicicleta, estação, locação, transação, conta do cliente, corrida e plano de assinatura. Bicicletas podem referenciar uma estação e incluir coordenadas e token de QR. Locações guardam dados do cliente, período, adicionais, meio de pagamento, situação e totais. Transações registram o método, valor e estado associado à locação.",
        "Os tipos TypeScript tornam visíveis os campos e relações, mas o armazenamento é um documento JSON agregado. Essa escolha facilita inspeção e inicialização de dados de demonstração; em contrapartida, consultas e atualizações exigem carregar e regravar o estado. Para produção, seria indicado normalizar entidades, definir chaves, restrições e política de auditoria em banco transacional."
    ]),
    page("6 ARQUITETURA E MODELAGEM", "6.4 Contratos da API", [
        "A API oferece rotas de autenticação, estado público, estado empresarial, bicicletas, reservas, pagamentos, carteira, cartões, assinaturas e corridas. Os contratos usam métodos HTTP e estruturas JSON com tipos compartilhados pelo cliente. Rotas de leitura retornam estado ou listas; rotas de alteração recebem corpo JSON e retornam a entidade afetada ou resultado.",
        "O cliente encapsula tratamento de status não bem-sucedido e apresenta mensagens de erro recebidas pelo servidor. Há rotas públicas de pagamento demonstrativo e cancelamento que exigem revisão de autorização para uso real. Uma especificação OpenAPI, limites de requisição, validação de esquema e testes de contrato são recomendações para evoluir a interface entre equipes."
    ]),
    page("6 ARQUITETURA E MODELAGEM", "6.5 Separação de responsabilidades", [
        "A separação entre visualização, acesso HTTP e domínio permite alterar uma camada sem reescrever todo o sistema. Componentes exibem e coletam informações; utilitários puros calculam distância, tarifas, formatação e validação; o servidor controla o estado persistente; os tipos descrevem entidades compartilhadas.",
        "Nem toda regra deve permanecer no navegador. Cálculos exibidos ao usuário podem ser repetidos para transparência, mas o total cobrado precisa ser recalculado e confirmado pelo servidor para evitar confiar em valores enviados pelo cliente. No protótipo, as funções de domínio do servidor concentram várias operações; a próxima etapa pode formalizar serviços e contratos de validação."
    ]),
    page("7 IMPLEMENTAÇÃO DO CLIENTE", "7.1 Navegação e composição", [
        "A aplicação apresenta seções para mapa, catálogo e áreas de conta ou operação. `App.tsx` mantém dados carregados, tema, seção ativa, estado de modais e contexto de autenticação. Componentes menores encapsulam interações específicas, como formulário de bicicleta, login, QR, reserva e pagamento.",
        "Esse arranjo reduz a concentração de marcação em um único componente, embora o coordenador ainda reúna responsabilidades de estado e carregamento. Uma evolução possível é agrupar estado por domínio ou adotar hooks dedicados, preservando a clareza e evitando introduzir abstrações maiores do que a complexidade exige."
    ]),
    page("7 IMPLEMENTAÇÃO DO CLIENTE", "7.2 Mapa e descoberta", [
        "A visualização de mapa combina estações e bicicletas, oferece filtros por categoria e ordena pontos pela distância calculada. O utilitário de mobilidade converte quilômetros em uma estimativa de caminhada e formata a distância em metros ou quilômetros. A seleção de bicicleta inicia uma jornada de reserva ou desbloqueio.",
        "Os cálculos são determinísticos e cobertos por testes de utilitário. A precisão operacional depende da qualidade das coordenadas e da atualização do inventário. Para uma implantação, seria necessário comparar posição registrada e localização real, indicar o horário da última atualização e decidir como apresentar uma bicicleta que se tornou indisponível entre a consulta e a confirmação."
    ]),
    page("7 IMPLEMENTAÇÃO DO CLIENTE", "7.3 Reserva e precificação", [
        "O fluxo de reserva coleta identificação e contato, período, duração e adicionais opcionais. A função `calculateRentalBreakdown` calcula subtotal, seguro, suporte de celular, desconto de duração longa e desconto PIX, retornando os componentes do valor. A interface pode exibir a composição para tornar o preço mais compreensível.",
        "O cálculo trata duração como pelo menos uma unidade inteira e evita tarifa base negativa. Essa normalização ajuda a função a produzir resultado, mas a interface e o servidor também devem rejeitar entradas fora das regras comerciais. A responsabilidade final pelo valor confirmado deve permanecer no backend, com total recalculado usando a tarifa vigente."
    ]),
    page("7 IMPLEMENTAÇÃO DO CLIENTE", "7.4 Carteira, pagamento e assinatura", [
        "A área financeira demonstrativa agrupa saldo, meios de pagamento salvos e planos de assinatura. Os componentes incluem recarga de carteira, cadastro e remoção de cartões, contratação ou cancelamento de planos e telas ilustrativas de PIX e NuPay. As opções e valores servem para explorar uma experiência de ponta a ponta.",
        "O repositório declara explicitamente um fluxo NuPay simulado; o payload PIX também é montado por função local e não comprova liquidação bancária. Em produção, a aplicação deveria delegar a geração e confirmação da cobrança a um provedor, receber notificações autenticadas e reconciliar o estado no servidor, sem armazenar dados completos de cartão."
    ]),
    page("7 IMPLEMENTAÇÃO DO CLIENTE", "7.5 Histórico, responsividade e tema", [
        "O histórico de corridas apresenta duração, distância, custo e indicadores estimados de atividade. Níveis de ciclista são calculados a partir da quilometragem total. A interface também suporta tema claro e escuro, navegação inferior móvel e elementos adaptados a telas pequenas.",
        "Calorias, distância e economia de CO₂ são estimativas produzidas por parâmetros por categoria, não medições de sensor nem avaliação individual. A exibição deve comunicar essa natureza estimada. A acessibilidade deve ser testada com teclado, leitor de tela, ampliação e contraste em ambos os temas; a presença de componentes responsivos não substitui essa verificação."
    ]),
    page("8 IMPLEMENTAÇÃO DO SERVIDOR", "8.1 Servidor Express", [
        "O servidor Express define endpoint de saúde, autenticação, leitura pública e operações de cliente e empresa. Os controladores convertem parâmetros e corpos JSON, chamam funções de domínio e traduzem exceções em respostas HTTP (OPENJS FOUNDATION, 2026). Em modo de desenvolvimento, o servidor integra middleware do Vite; em produção, serve arquivos estáticos compilados (VITE, 2026).",
        "A estrutura favorece execução simples com uma aplicação de processo único. Antes de disponibilizar publicamente, devem ser adicionados limites de corpo, validação de esquema, logs sem dados pessoais desnecessários, tratamento consistente de exceções e controles de abuso. O endpoint de saúde confirma que o processo responde, não que todas as dependências ou integrações externas estejam operacionais."
    ]),
    page("8 IMPLEMENTAÇÃO DO SERVIDOR", "8.2 Persistência JSON", [
        "O módulo de armazenamento mantém o estado em `data/locubikes-db.json`, inicializa dados de demonstração quando o arquivo não existe e valida algumas estruturas principais ao carregar. Para salvar, escreve primeiro um arquivo temporário e depois o renomeia para o caminho final, reduzindo a chance de observar um arquivo parcialmente escrito.",
        "Essa estratégia não equivale a transação de banco de dados. Duas gravações concorrentes podem perder atualizações, e a validação estrutural não garante todas as invariantes entre entidades. O arquivo também precisa de permissões e backup adequados. A evolução recomendada é migrar para banco transacional com migrações, política de retenção e recuperação testada."
    ]),
    page("8 IMPLEMENTAÇÃO DO SERVIDOR", "8.3 Ciclo de vida da locação", [
        "A criação de locação verifica dados do cliente e bicicleta, calcula os valores e cria registros de locação e transação. As ações subsequentes de pagamento, conclusão e cancelamento alteram o estado das entidades. A interface de gestão consome os dados administrativos e apresenta operações compatíveis com o ciclo de vida.",
        "Um ciclo explícito facilita definir transições legais: criada, pendente, ativa, concluída ou cancelada, conforme o fluxo adotado. A implementação deve impedir duplicidade, proteger operações que não pertencem ao usuário e registrar quem realizou cada alteração. Em uma versão comercial, uma máquina de estados testável ajudaria a tornar essas regras mais fáceis de auditar."
    ]),
    page("8 IMPLEMENTAÇÃO DO SERVIDOR", "8.4 Corrida e desbloqueio por código", [
        "O utilitário de mobilidade interpreta código simples, token prefixado ou URL com sufixo compatível. A função de domínio localiza a bicicleta, aplica regras de disponibilidade e inicia uma corrida associada à conta de demonstração. O encerramento define destino e duração, calcula valor e estatísticas e atualiza o estado da bicicleta.",
        "O fluxo é uma representação de software do desbloqueio. Não há evidência de comunicação com cadeado inteligente ou leitura por hardware no repositório. Em implantação, o QR deve identificar um ativo, mas não funcionar como credencial secreta; seria necessário um comando autenticado, confirmação do dispositivo, expiração, idempotência e registro de falhas."
    ]),
    page("8 IMPLEMENTAÇÃO DO SERVIDOR", "8.5 Autenticação empresarial", [
        "O login empresarial valida credenciais configuradas no ambiente, cria uma sessão e entrega token ao cliente. As chamadas protegidas enviam o token no cabeçalho Authorization, e o middleware consulta a sessão antes de permitir a operação. O cliente armazena o token no navegador e limpa a sessão ao sair ou quando a verificação falha.",
        "Essa solução é suficiente para demonstrar controle de acesso, mas precisa de revisão antes de uso real. Devem ser avaliados expiração e rotação de token, armazenamento seguro, proteção contra força bruta, recuperação de senha, contas individuais, auditoria e privilégio mínimo. As credenciais de demonstração não devem ser reutilizadas em produção."
    ]),
    page("9 TESTES E RESULTADOS", "9.1 Testes unitários existentes", [
        "O repositório contém testes com `node:test` para funções de precificação e mobilidade. Os casos de preço verificam subtotal, adicionais, descontos, formatação, validação de campos e geração determinística de payload PIX. Os testes de mobilidade cobrem distância, interpretação de códigos, custo por minuto, janela gratuita de assinatura, estatísticas e opções de parcelas NuPay.",
        "Esses testes são úteis porque exercitam regras puras sem navegador ou servidor. A existência dos arquivos demonstra cenários definidos; para declarar uma execução bem-sucedida, deve-se rodar o comando no ambiente com dependências instaladas e registrar o resultado. Não há, no repositório observado, evidência de testes end-to-end ou integração para todas as rotas."
    ]),
    page("9 TESTES E RESULTADOS", "9.2 Cenários críticos a ampliar", [
        "A suíte pode ser ampliada com casos de limite e transição de estado. Para preços, testar duração mínima, limite máximo, tarifa zero recebida de forma indevida, arredondamento e combinações de descontos. Para mobilidade, testar coordenadas coincidentes, entradas QR malformadas, duração negativa e valores extremos.",
        "No servidor, cenários prioritários incluem bicicleta inexistente, bicicleta já alugada, pagamento repetido, tentativa de concluir locação cancelada e operação empresarial sem token válido. Esses testes devem verificar tanto o código HTTP quanto o estado persistido após a solicitação, de forma isolada e reprodutível."
    ]),
    page("9 TESTES E RESULTADOS", "9.3 Testes de interface e integração", [
        "Testes de interface podem validar que o usuário consegue encontrar uma bicicleta, preencher uma reserva, receber um erro compreensível e consultar o histórico. Testes de integração podem iniciar o servidor com armazenamento temporário, enviar solicitações reais à API e confirmar contratos e efeitos de estado.",
        "A camada de apresentação também merece testes de teclado, foco de modal, leitores de tela e telas pequenas. Um conjunto automatizado com dados isolados e limpeza garantida evita depender do arquivo de produção ou de dados de demonstração que possam mudar entre execuções."
    ]),
    page("9 TESTES E RESULTADOS", "9.4 Resultado da análise", [
        "A análise identifica uma base funcional de demonstração com separação entre cliente e servidor, modelos TypeScript compartilhados, regras de preço e mobilidade isoladas e testes unitários direcionados. A documentação do repositório descreve execução local, construção e opções de hospedagem.",
        "Os principais limites encontrados são persistência simples em JSON, ausência de integração financeira real, falta de evidência de testes de API e interface, e necessidade de endurecer autenticação e validação. Esses resultados descrevem o escopo do protótipo; não representam medição de desempenho, auditoria formal ou validação de conformidade regulatória."
    ]),
    page("10 SEGURANÇA, PRIVACIDADE E ACESSIBILIDADE", "10.1 Proteção de dados pessoais", [
        "O domínio inclui nome, e-mail, telefone e CPF em dados de reserva, além de informações de pagamento e histórico de uso. Esses dados demandam propósito explícito, minimização, transparência, controle de acesso, retenção limitada e canal para atender direitos dos titulares, conforme a legislação aplicável (BRASIL, 2018). A inclusão de campos no protótipo não demonstra que haja base legal ou política de privacidade implementada."
        "Antes de operação real, deve-se mapear finalidade e fluxo de cada dado, limitar coleta ao necessário, remover dados de logs e definir prazos de retenção. Dados financeiros devem ser tratados por provedor apropriado. A avaliação jurídica e de privacidade deve ser feita por responsáveis competentes; este trabalho não constitui parecer legal."
    ]),
    page("10 SEGURANÇA, PRIVACIDADE E ACESSIBILIDADE", "10.2 Controles técnicos recomendados", [
        "A proteção deve abranger validação no servidor, autorização em cada rota, transporte HTTPS, gerenciamento de segredo por ambiente, expiração de sessão, limitação de requisições e registro de eventos administrativos. A interface pode validar para orientar, mas nunca deve ser o único ponto de controle.",
        "Um processo de segurança deve incluir revisão de dependências, configuração de cabeçalhos, backups, controle de acesso ao arquivo de dados, testes negativos e plano de resposta a incidentes. A aplicação de demonstração não deve receber informações reais de clientes ou cartões. Recomendações devem ser priorizadas por risco e revisadas antes de exposição pública."
    ]),
    page("10 SEGURANÇA, PRIVACIDADE E ACESSIBILIDADE", "10.3 Acessibilidade e inclusão", [
        "A acessibilidade exige que funções estejam disponíveis para pessoas com diferentes capacidades e formas de interação. Devem ser verificados contraste, rótulos programáticos, ordem de foco, mensagens de erro associadas a campos, navegação sem mouse, zoom e linguagem compreensível. Modais precisam manter o foco de forma previsível e permitir fechamento acessível.",
        "O suporte a tema escuro, layout móvel e indicadores de estado é um ponto de partida, não uma certificação. Testes com ferramentas automatizadas devem ser combinados com avaliação manual e participação de pessoas usuárias. Mapas visuais devem oferecer alternativas textuais para localizar e comparar estações."
    ]),
    page("11 IMPLANTAÇÃO E MANUTENÇÃO", "11.1 Construção e hospedagem", [
        "O projeto configura Vite para compilar a interface e Express para servi-la junto à API. Arquivos de implantação contemplam Docker e provedores de hospedagem documentados no README. O endpoint de saúde pode ser utilizado pelo provedor para verificar se o processo responde.",
        "Uma implantação responsável requer segredo configurado fora do código, volume persistente ou banco adequado, HTTPS, monitoramento, política de backup e processo de atualização. O serviço de saúde deve ser complementado por observabilidade de erros e dependências. Cada ambiente deve ter dados e credenciais próprios, sem reaproveitar dados de demonstração."
    ]),
    page("11 IMPLANTAÇÃO E MANUTENÇÃO", "11.2 Manutenção e evolução", [
        "A manutenção deve priorizar correção de defeitos, atualização de dependências, revisão de requisitos e migração de dados. Mudanças em tarifas ou estados precisam atualizar tipos, validações, interface e testes em conjunto. A documentação deve refletir o comportamento atual, especialmente quando uma simulação passar a ser substituída por integração real.",
        "Uma fila evolutiva razoável começa por testes de API e persistência, segue para banco transacional e autenticação robusta, e depois incorpora integração de pagamento e dispositivos. Cada etapa deve ter critérios de aceite, plano de reversão e análise de impacto em dados."
    ]),
    page("12 CONSIDERAÇÕES FINAIS", "12.1 Síntese", [
        "A LocuBikes demonstra como uma aplicação web progressiva pode integrar descoberta de bicicletas, reserva, pagamentos demonstrativos, histórico de corridas e gestão de frota. A análise documentou camadas, modelos, principais rotas, cálculos, testes existentes e limites, oferecendo uma base para apresentação técnica no curso Técnico em Desenvolvimento de Sistemas.",
        "O objetivo foi alcançado no âmbito de descrição e avaliação do protótipo. Para converter a demonstração em serviço real, ainda são necessários validação com usuários, critérios de qualidade, persistência transacional, controles de segurança e privacidade, integração financeira homologada, testes de ponta a ponta e definição operacional. A evolução deve ser incremental, verificável e supervisionada pela instituição e pelos responsáveis pelo produto."
    ]),
    page("REFERÊNCIAS", "Referências normativas e legais", [
        "ASSOCIAÇÃO BRASILEIRA DE NORMAS TÉCNICAS. ABNT NBR 14724:2024: informação e documentação — trabalhos acadêmicos — apresentação. Rio de Janeiro: ABNT, 2024.",
        "ASSOCIAÇÃO BRASILEIRA DE NORMAS TÉCNICAS. ABNT NBR 10520:2023: informação e documentação — citações em documentos — apresentação. Rio de Janeiro: ABNT, 2023.",
        "ASSOCIAÇÃO BRASILEIRA DE NORMAS TÉCNICAS. ABNT NBR 6023:2025: informação e documentação — referências — elaboração. Rio de Janeiro: ABNT, 2025.",
        "ASSOCIAÇÃO BRASILEIRA DE NORMAS TÉCNICAS. ABNT NBR 6028:2021: informação e documentação — resumo, resenha e recensão — apresentação. Rio de Janeiro: ABNT, 2021.",
        "BRASIL. Lei nº 13.709, de 14 de agosto de 2018. Lei Geral de Proteção de Dados Pessoais (LGPD). Brasília, DF: Presidência da República, 2018."
    ]),
    page("REFERÊNCIAS", "Referências técnicas e do projeto", [
        "LOCUBIKES. Repositório do projeto LocuBikes: código-fonte, testes e documentação técnica. 2026. Arquivos consultados: README.md, src/, server/ e configurações de implantação.",
        "META. React documentation. Disponível em: https://react.dev/learn. Acesso em: 4 dez. 2026.",
        "MICROSOFT. TypeScript documentation. Disponível em: https://www.typescriptlang.org/docs/. Acesso em: 4 dez. 2026.",
        "OPENJS FOUNDATION. Express: web framework for Node.js. Disponível em: https://expressjs.com/. Acesso em: 4 dez. 2026.",
        "VITE. Vite guide. Disponível em: https://vite.dev/guide/. Acesso em: 4 dez. 2026.",
        "MDN WEB DOCS. Progressive web apps. Disponível em: https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps. Acesso em: 4 dez. 2026."
    ]),
    page("APÊNDICE A — MANUAL DE USO", "A.1 Acesso inicial", [
        "Para executar o sistema localmente, prepare Node.js compatível com a versão indicada no README e instale as dependências do projeto. Inicie o servidor de desenvolvimento pelo script npm `dev` e abra a URL local apresentada no terminal. Em uma implantação de produção, use o processo definido pelo provedor e confirme a rota de saúde antes de divulgar o acesso.",
        "O conteúdo inicial pode ser populado com dados de demonstração pelo módulo de armazenamento. Não cadastre informações pessoais reais no ambiente de demonstração. A equipe deve configurar variáveis de ambiente próprias e não publicar arquivos de dados ou segredos."
    ]),
    page("APÊNDICE A — MANUAL DE USO", "A.2 Localizar bicicletas", [
        "Na tela pública, o cliente pode consultar estações e bicicletas disponíveis, filtrar por categoria e selecionar um item para visualizar características e tarifas. A distância apresentada é estimada em linha reta a partir de coordenadas configuradas; o tempo de caminhada é uma aproximação e não uma rota de navegação.",
        "Caso a rede esteja indisponível, alguns dados públicos podem vir do cache. Confirme a atualização antes de iniciar uma operação. Informações em cache não garantem que a bicicleta continue disponível."
    ]),
    page("APÊNDICE A — MANUAL DE USO", "A.3 Criar uma reserva", [
        "Selecione uma bicicleta, escolha locação por hora ou por dia, informe a duração e a data de retirada e selecione os adicionais disponíveis. Preencha os dados solicitados e escolha o meio de pagamento de demonstração. Revise subtotal, encargos e descontos antes de confirmar.",
        "Se o formulário apontar erro, corrija os campos destacados. A confirmação no protótipo registra dados locais no servidor, mas não comprova cobrança bancária. Para consulta posterior, utilize o código de reserva ou os recursos de pesquisa disponibilizados pela interface."
    ]),
    page("APÊNDICE A — MANUAL DE USO", "A.4 Iniciar e encerrar corrida", [
        "Abra a opção de desbloqueio e informe um código no formato aceito, como `LOC-01`, um token prefixado compatível ou uma URL terminada no código da bicicleta. A aplicação valida o código e, quando as regras permitem, inicia uma corrida de demonstração.",
        "Ao terminar, escolha o comando de encerramento e informe uma estação de destino quando disponível. O sistema calcula duração, valor e indicadores estimados. Este fluxo não aciona trava física; não use a tela como confirmação de desbloqueio de equipamento real."
    ]),
    page("APÊNDICE A — MANUAL DE USO", "A.5 Carteira e conta", [
        "A área de conta apresenta saldo demonstrativo, cartões mascarados, assinatura e histórico de corridas. O usuário pode testar recarga, contratação de plano e visualização de comprovantes simulados. Cartões completos e códigos de segurança não devem ser inseridos em ambientes de teste.",
        "As estatísticas de distância, calorias e CO₂ são aproximações baseadas em parâmetros de categoria e duração. Elas servem para demonstrar apresentação de dados, não para fins médicos, fiscais ou ambientais certificados."
    ]),
    page("APÊNDICE A — MANUAL DE USO", "A.6 Gestão empresarial", [
        "O operador acessa a opção empresarial e se autentica com credenciais definidas para o ambiente. No painel, pode consultar a frota e utilizar os formulários de inclusão ou edição de bicicletas, acompanhar reservas e consultar lançamentos financeiros demonstrativos.",
        "Ao concluir uma operação, confirme se a lista foi atualizada. Em ambiente real, cada ação deve ser executada por uma conta individual com permissões adequadas. Credenciais de demonstração não devem ser compartilhadas nem reutilizadas em produção."
    ]),
    page("APÊNDICE B — CATÁLOGO DA API", "B.1 Rotas públicas e de autenticação", [
        "O servidor disponibiliza uma rota de saúde e rotas de login, consulta de sessão e logout. A consulta pública de estado pode receber códigos de reserva e uma expressão de pesquisa. O desenho abaixo é um catálogo resumido para apoiar leitura do código, não uma especificação OpenAPI completa.",
    ], table=[
        ["Método e rota", "Finalidade", "Acesso"],
        ["GET /api/health", "Verificar resposta do processo", "Público"],
        ["POST /api/auth/login", "Criar sessão empresarial", "Público"],
        ["GET /api/auth/me", "Validar sessão atual", "Token"],
        ["POST /api/auth/logout", "Encerrar sessão", "Token"],
        ["GET /api/public/state", "Consultar dados públicos", "Público"],
    ]),
    page("APÊNDICE B — CATÁLOGO DA API", "B.2 Rotas de bicicleta e locação", [
        "Rotas de bicicleta permitem leitura, cadastro, atualização parcial e remoção. Operações de gestão são protegidas por autenticação empresarial. Rotas de reserva criam uma locação, registram pagamento, concluem devolução ou cancelam uma solicitação conforme as regras do servidor.",
        "O corpo de cada solicitação deve ser conferido no cliente e validado novamente no servidor. As respostas de erro possuem status HTTP e mensagem. O catálogo não descreve todos os campos possíveis; os tipos de `src/types/bike.ts` e funções de `src/api/client.ts` são a referência do contrato atual."
    ], table=[
        ["Método e rota", "Finalidade", "Acesso observado"],
        ["GET /api/bikes", "Listar bicicletas", "Público"],
        ["POST /api/bikes", "Criar bicicleta", "Empresarial"],
        ["PATCH /api/bikes/:id", "Atualizar bicicleta", "Empresarial"],
        ["DELETE /api/bikes/:id", "Remover bicicleta", "Empresarial"],
        ["POST /api/rentals", "Criar locação", "Público no protótipo"],
        ["POST /api/rentals/:id/pay", "Liquidar pagamento demonstrativo", "Público no protótipo"],
    ]),
    page("APÊNDICE B — CATÁLOGO DA API", "B.3 Rotas de cliente e carteira", [
        "As rotas de cliente permitem recarga de carteira, gestão de cartões salvos, contratação ou cancelamento de assinatura e consulta agregada de estado. As operações de cartão e pagamento são demonstrativas e não devem receber dados financeiros reais.",
        "Os endpoints de corrida iniciam uma corrida a partir de entrada QR e encerram uma corrida ativa. Os parâmetros opcionais incluem estação final e duração substituta para demonstração. Em produção, duração e valor precisam ser determinados por fonte confiável no servidor, com proteção contra repetição de solicitação."
    ], table=[
        ["Método e rota", "Operação"],
        ["POST /api/customer/wallet/topup", "Recarga de demonstração"],
        ["POST /api/customer/cards", "Adicionar cartão demonstrativo"],
        ["DELETE /api/customer/cards/:id", "Remover cartão salvo"],
        ["POST /api/customer/subscriptions", "Ativar plano"],
        ["POST /api/rides/unlock", "Iniciar corrida"],
        ["POST /api/rides/:id/finish", "Encerrar corrida"],
    ]),
    page("APÊNDICE B — CATÁLOGO DA API", "B.4 Rotas empresariais", [
        "O estado empresarial retorna bicicletas, estações, reservas e transações. A consulta de transações e o estado completo exigem token; a conclusão de uma locação também é protegida. A matriz de autorização deve ser revista antes de qualquer exposição externa, pois a configuração observada inclui operações públicas demonstrativas relacionadas a reservas e pagamentos.",
        "Um contrato formal futuro deve especificar autenticação, códigos de erro, esquemas, limites e idempotência. A documentação deve ser gerada ou testada contra as rotas efetivamente publicadas para evitar divergência."
    ], table=[
        ["Método e rota", "Finalidade", "Proteção"],
        ["GET /api/company/state", "Estado administrativo", "Empresarial"],
        ["GET /api/transactions", "Consultar transações", "Empresarial"],
        ["POST /api/rentals/:id/complete", "Concluir devolução", "Empresarial"],
        ["POST /api/rentals/:id/cancel", "Cancelar locação", "Sem proteção no código atual"],
    ]),
    page("APÊNDICE C — PLANO DE TESTES", "C.1 Casos de precificação", [
        "Os casos a seguir complementam os testes unitários existentes e podem ser implementados antes de uma alteração de regras. Cada teste deve verificar o resultado monetário e também garantir que entradas inválidas não gerem uma confirmação bem-sucedida.",
    ], table=[
        ["ID", "Cenário", "Resultado esperado"],
        ["P-01", "Hora sem adicionais", "Subtotal igual a tarifa × duração"],
        ["P-02", "Diária por três dias", "Desconto de longa duração aplicado"],
        ["P-03", "PIX com adicionais", "Desconto aplicado após encargos e desconto longo"],
        ["P-04", "Duração fora do intervalo", "Erro de validação visível"],
        ["P-05", "Arredondamento de centavos", "Total com duas casas decimais"],
    ]),
    page("APÊNDICE C — PLANO DE TESTES", "C.2 Casos de corrida e QR", [
        "Os testes de corrida devem usar um estado inicial isolado. Além dos casos já cobertos para interpretação de código, distância e custo, é necessário exercitar a interação com a bicicleta e a persistência.",
    ], table=[
        ["ID", "Cenário", "Resultado esperado"],
        ["R-01", "Código QR válido e bicicleta disponível", "Corrida iniciada uma única vez"],
        ["R-02", "Código inválido", "Solicitação recusada sem mutação"],
        ["R-03", "Bicicleta já alugada", "Nova corrida recusada"],
        ["R-04", "Encerramento repetido", "Estado terminal preservado"],
        ["R-05", "Duração extrema", "Entrada rejeitada ou limitada por regra explícita"],
    ]),
    page("APÊNDICE C — PLANO DE TESTES", "C.3 Casos de autorização e API", [
        "Os testes de API devem iniciar um servidor e armazenamento temporários, enviar solicitações reais e verificar status, payload e estado final. Os testes negativos são essenciais para confirmar que a proteção ocorre no servidor e não apenas na interface.",
    ], table=[
        ["ID", "Cenário", "Resultado esperado"],
        ["A-01", "Estado empresarial sem token", "401 e nenhum dado administrativo"],
        ["A-02", "Token inválido", "401 e operação não executada"],
        ["A-03", "Cadastro com tarifa inválida", "4xx com mensagem de validação"],
        ["A-04", "Identificador inexistente", "404 ou erro de domínio documentado"],
        ["A-05", "Solicitação duplicada", "Sem cobrança ou locação duplicada"],
    ]),
    page("APÊNDICE D — GLOSSÁRIO E DADOS", "D.1 Glossário do domínio", [
        "Bicicleta: ativo locável identificado por código; estação: local lógico associado a bicicletas; locação: reserva de uso por período; corrida: deslocamento iniciado por fluxo QR; transação: registro de valor e meio de pagamento; carteira: saldo de demonstração; assinatura: plano com franquia de minutos; PWA: aplicação web progressiva; service worker: script de navegador que controla cache e eventos offline.",
        "QR: código bidimensional usado neste protótipo como entrada textual; API: interface HTTP entre cliente e servidor; Bearer token: credencial enviada no cabeçalho Authorization; Haversine: método aproximado para distância entre coordenadas sobre uma esfera."
    ]),
    page("APÊNDICE D — GLOSSÁRIO E DADOS", "D.2 Principais entidades tipadas", [
        "As interfaces em `src/types/bike.ts` descrevem os principais registros. `Bike` inclui identificador, código, categoria, quadro, tarifas, condição e localização opcional. `Rental` contém bicicleta, cliente, período, adicionais, pagamento e valores. `Transaction` registra método, parcelas, quantia e situação.",
        "`Station` armazena nome, endereço, coordenadas e capacidade. `CustomerAccountState` reúne saldo, cartões salvos, assinatura, corrida ativa e histórico. Os campos são adequados para o protótipo; uma aplicação real deve separar dados pessoais, definir identificadores estáveis, minimizar armazenamento e documentar retenção."
    ]),
]


def set_cell_shading(cell, fill):
    properties = cell._tc.get_or_add_tcPr()
    shading = OxmlElement("w:shd")
    shading.set(qn("w:fill"), fill)
    properties.append(shading)


def add_page_field(paragraph):
    field = OxmlElement("w:fldSimple")
    field.set(qn("w:instr"), "PAGE")
    paragraph._p.append(field)


def add_table(document, rows):
    table = document.add_table(rows=0, cols=len(rows[0]))
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    for row_index, values in enumerate(rows):
        cells = table.add_row().cells
        for cell, value in zip(cells, values):
            cell.text = value
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            for paragraph in cell.paragraphs:
                paragraph.paragraph_format.first_line_indent = Cm(0)
                paragraph.paragraph_format.line_spacing = 1.0
                paragraph.paragraph_format.space_after = Pt(2)
                for run in paragraph.runs:
                    run.font.name = "Times New Roman"
                    run.font.size = Pt(10)
                    if row_index == 0:
                        run.bold = True
            if row_index == 0:
                set_cell_shading(cell, "D9E2F3")
    return table


def add_diagram(document, kind):
    diagrams = {
        "architecture": [
            "NAVEGADOR (React + TypeScript + PWA)",
            "                 ⇅ HTTP / JSON",
            "CLIENTE TIPADO (src/api/client.ts)",
            "                 ⇅",
            "SERVIDOR EXPRESS (server.ts)",
            "                 ⇅ regras de domínio",
            "ARMAZENAMENTO JSON (server/store.ts)",
        ],
        "request": [
            "Ação do usuário",
            "      ↓",
            "Componente React → cliente HTTP → rota Express",
            "      ↑                                  ↓",
            "Atualização da interface ← JSON ← regra de domínio",
        ],
    }
    caption = (
        "Figura 1 – Arquitetura lógica simplificada"
        if kind == "architecture"
        else "Figura 2 – Fluxo simplificado de uma solicitação"
    )
    paragraph = document.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    paragraph.paragraph_format.first_line_indent = Cm(0)
    paragraph.paragraph_format.line_spacing = 1.0
    for index, line in enumerate(diagrams[kind]):
        run = paragraph.add_run(line)
        run.font.name = "Courier New"
        run.font.size = Pt(10)
        if index < len(diagrams[kind]) - 1:
            run.add_break()
    cap = document.add_paragraph(caption)
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap.paragraph_format.first_line_indent = Cm(0)
    for run in cap.runs:
        run.font.size = Pt(10)
        run.italic = True


def add_body_page(document, item, is_section_start):
    section = item["section"]
    heading = item["heading"]
    if is_section_start:
        section_heading = document.add_paragraph(style="Heading 1")
        section_heading.alignment = WD_ALIGN_PARAGRAPH.LEFT
        section_heading.add_run(section)
    if heading != section:
        paragraph = document.add_paragraph(style="Heading 2")
        paragraph.add_run(heading)

    for text in item["paragraphs"]:
        paragraph = document.add_paragraph(text)
        if section == "REFERÊNCIAS":
            paragraph.paragraph_format.left_indent = Cm(0)
            paragraph.paragraph_format.first_line_indent = Cm(0)
            paragraph.paragraph_format.line_spacing = 1.0
            paragraph.paragraph_format.space_after = Pt(8)

    for bullet in item["bullets"]:
        paragraph = document.add_paragraph(style="List Bullet")
        paragraph.paragraph_format.left_indent = Cm(1.25)
        paragraph.paragraph_format.first_line_indent = Cm(0)
        paragraph.add_run(bullet)

    if item["table"]:
        add_table(document, item["table"])
    if item["figure"]:
        add_diagram(document, item["figure"])


def add_front_page(document, title, paragraphs, centered=False):
    heading = document.add_paragraph()
    heading.alignment = WD_ALIGN_PARAGRAPH.CENTER
    heading.paragraph_format.first_line_indent = Cm(0)
    run = heading.add_run(title)
    run.bold = True
    run.font.size = Pt(12)
    for text in paragraphs:
        paragraph = document.add_paragraph(text)
        if centered:
            paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            paragraph.paragraph_format.first_line_indent = Cm(0)


def configure_document(document):
    section = document.sections[0]
    section.page_width = Cm(21)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(3)
    section.left_margin = Cm(3)
    section.bottom_margin = Cm(2)
    section.right_margin = Cm(2)
    normal = document.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal.font.size = Pt(12)
    normal._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    normal.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    normal.paragraph_format.first_line_indent = Cm(1.25)
    normal.paragraph_format.line_spacing = 1.5
    normal.paragraph_format.space_after = Pt(0)
    for style_name in ("Heading 1", "Heading 2"):
        style = document.styles[style_name]
        style.font.name = "Times New Roman"
        style.font.size = Pt(12)
        style.font.bold = True
        style._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
        style.paragraph_format.first_line_indent = Cm(0)
        style.paragraph_format.space_before = Pt(0)
        style.paragraph_format.space_after = Pt(12)
        style.paragraph_format.keep_with_next = True
    document.styles["Heading 1"].paragraph_format.page_break_before = False


def build():
    if len(PAGES) < 61:
        raise ValueError("O trabalho precisa conter ao menos 70 páginas, incluindo elementos pré-textuais.")
    document = Document()
    configure_document(document)

    front_pages = [
        ("", [
            "SERVIÇO NACIONAL DE APRENDIZAGEM INDUSTRIAL",
            "SENAI ROBERTO SIMONSEN",
            "",
            AUTHOR,
            "",
            TITLE,
            "",
            "SÃO PAULO – SP",
            "2026",
        ]),
        ("", [
            AUTHOR,
            "",
            TITLE,
            "",
            "Trabalho acadêmico apresentado ao curso Técnico em Desenvolvimento de Sistemas do SENAI Roberto Simonsen como requisito parcial para conclusão do curso.",
            "",
            "Orientador(a): __________________________________________",
            "",
            "SÃO PAULO – SP",
            "2026",
        ]),
        ("FICHA CATALOGRÁFICA", [
            "ESPAÇO RESERVADO PARA A FICHA CATALOGRÁFICA OFICIAL.",
            "",
            "A ficha deve ser emitida ou validada pela biblioteca/instituição conforme as regras aplicáveis. Este campo provisório não substitui o documento catalográfico.",
        ]),
        ("FOLHA DE APROVAÇÃO", [
            AUTHOR,
            TITLE,
            "Trabalho acadêmico apresentado ao curso Técnico em Desenvolvimento de Sistemas do SENAI Roberto Simonsen.",
            "",
            "Aprovado em: ____ / ____ / ______",
            "",
            "__________________________________________",
            "Orientador(a)",
            "",
            "__________________________________________",
            "Avaliador(a)",
        ]),
        ("RESUMO", [
            "Este trabalho descreve a LocuBikes, aplicação web progressiva desenvolvida como protótipo para demonstrar aluguel de bicicletas e gestão de frota. O sistema integra interface React e TypeScript, servidor Express, API HTTP, regras de domínio, persistência em arquivo JSON e recursos de instalação PWA. São analisados requisitos, modelos, fluxos de reserva e corrida, cálculos de tarifa, administração empresarial, testes existentes, implantação, privacidade e limitações. A inspeção do repositório identifica testes unitários para funções de precificação e mobilidade, mas não comprova testes abrangentes de API, interface ou operação real. Pagamentos e desbloqueio são tratados como simulações; não se presume integração financeira ou com dispositivos físicos. Conclui-se que o protótipo oferece uma base didática para explorar desenvolvimento full-stack, enquanto uma evolução para produção requer banco transacional, validação de segurança, governança de dados, integração homologada e validação com usuários.",
            "Palavras-chave: desenvolvimento de sistemas; mobilidade urbana; bicicleta compartilhada; aplicação web progressiva; gestão de frota.",
        ]),
        ("ABSTRACT", [
            "This paper describes LocuBikes, a progressive web application prototype for bicycle rental and fleet management. The system combines a React and TypeScript interface, an Express server, an HTTP API, domain rules, JSON-file persistence and PWA installation features. The study examines requirements, data models, booking and ride flows, pricing calculations, company operations, existing tests, deployment, privacy and limitations. Repository inspection identifies unit tests for pricing and mobility functions, but does not demonstrate comprehensive API, interface or real-world operational testing. Payments and bike unlocking are treated as simulations; no financial-provider or physical-device integration is assumed. The prototype provides a learning foundation for full-stack development, while production use would require a transactional database, security validation, data governance, approved integrations and user testing.",
            "Keywords: systems development; urban mobility; bike sharing; progressive web application; fleet management.",
        ]),
        ("LISTA DE ABREVIATURAS E SIGLAS", [
            "ABNT — Associação Brasileira de Normas Técnicas",
            "API — Application Programming Interface",
            "CPF — Cadastro de Pessoas Físicas",
            "HTTP — Hypertext Transfer Protocol",
            "JSON — JavaScript Object Notation",
            "LGPD — Lei Geral de Proteção de Dados Pessoais",
            "PWA — Progressive Web Application",
            "QR — Quick Response",
            "UI — User Interface",
            "UX — User Experience",
        ]),
        ("LISTA DE FIGURAS E QUADROS", [
            "Figura 1 – Arquitetura lógica simplificada ........................................ {figure1}",
            "Figura 2 – Fluxo simplificado de uma solicitação ............................. {figure2}",
            "Quadro 1 – Rastreabilidade de requisitos ........................................ {matrix}",
            "Quadro 2 – Rotas e permissões da API .............................................. {api}",
            "Quadro 3 – Casos de teste propostos ............................................... {tests}",
        ]),
        ("SUMÁRIO", []),
    ]
    page_by_heading = {item["heading"]: 10 + index for index, item in enumerate(PAGES)}
    front_pages[7] = (
        front_pages[7][0],
        [
            line.format(
                figure1=page_by_heading["6.1 Visão arquitetural"],
                figure2=page_by_heading["6.2 Fluxo de uma solicitação"],
                matrix=page_by_heading["5.6 Rastreabilidade de requisitos"],
                api=page_by_heading["B.2 Rotas de bicicleta e locação"],
                tests=page_by_heading["C.1 Casos de precificação"],
            )
            for line in front_pages[7][1]
        ],
    )

    for title, paragraphs in front_pages[:-1]:
        add_front_page(document, title, paragraphs, centered=(title == ""))
        document.add_page_break()

    summary = document.add_paragraph()
    summary.alignment = WD_ALIGN_PARAGRAPH.CENTER
    summary.paragraph_format.first_line_indent = Cm(0)
    summary.add_run("SUMÁRIO").bold = True
    starts = {}
    for index, item in enumerate(PAGES):
        starts.setdefault(item["section"], 10 + index)
    for section_name, page_number in starts.items():
        paragraph = document.add_paragraph()
        paragraph.paragraph_format.first_line_indent = Cm(0)
        paragraph.paragraph_format.line_spacing = 1.0
        paragraph.paragraph_format.space_after = Pt(4)
        paragraph.add_run(section_name)
        paragraph.add_run("." * max(3, 70 - len(section_name)))
        paragraph.add_run(str(page_number))

    body_section = document.add_section(WD_SECTION.NEW_PAGE)
    body_section.page_width = Cm(21)
    body_section.page_height = Cm(29.7)
    body_section.top_margin = Cm(3)
    body_section.left_margin = Cm(3)
    body_section.bottom_margin = Cm(2)
    body_section.right_margin = Cm(2)
    body_section.header.is_linked_to_previous = False
    header = body_section.header.paragraphs[0]
    header.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    header.paragraph_format.first_line_indent = Cm(0)
    header.paragraph_format.line_spacing = 1.0
    add_page_field(header)
    page_number = OxmlElement("w:pgNumType")
    page_number.set(qn("w:start"), "10")
    body_section._sectPr.append(page_number)

    seen_sections = set()
    for index, item in enumerate(PAGES):
        is_section_start = item["section"] not in seen_sections
        add_body_page(document, item, is_section_start)
        seen_sections.add(item["section"])
        if index != len(PAGES) - 1:
            document.add_page_break()

    document.core_properties.title = TITLE
    document.core_properties.author = AUTHOR
    document.core_properties.subject = "Trabalho acadêmico — Técnico em Desenvolvimento de Sistemas"
    document.core_properties.keywords = "LocuBikes, PWA, bicicleta, desenvolvimento de sistemas, SENAI"
    document.save(OUTPUT)
    print(f"Arquivo: {OUTPUT}")
    print(f"Paginação estrutural mínima: {len(front_pages) + len(PAGES)} páginas")


if __name__ == "__main__":
    build()
