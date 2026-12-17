[English](README.md) · **Português (Brasil)** · [Español](README.es.md)

# diretorios-seo-local

[![Conteúdo: CC BY 4.0](https://img.shields.io/badge/Conte%C3%BAdo-CC%20BY%204.0-lightgrey.svg)](LICENSE) [![Código: MIT](https://img.shields.io/badge/C%C3%B3digo-MIT-yellow.svg)](LICENSE-CODE) [![validate](https://github.com/LucasFerrazSEO/diretorios-seo-local/actions/workflows/validate.yml/badge.svg)](https://github.com/LucasFerrazSEO/diretorios-seo-local/actions/workflows/validate.yml)

Lista curada de **diretórios brasileiros para SEO local**, citações de NAP
(nome, endereço e telefone), AEO e GEO. Os diretórios estão separados em
**gerais** (plataformas de mapa, guias de empresas, reputação, dados de CNPJ)
e **de nicho** (direito, saúde, contabilidade, agências, imóveis,
restaurantes, serviços para casa e outros). Cada um traz link, modelo de
cobrança (grátis, freemium, pago, comissão), tipo de cadastro (manual,
reivindicar, automático, registro oficial, editorial), prioridade de 1 a 3 e
uma observação curta. Há também uma seção de diretórios dos **Estados Unidos**
para brasileiros com empresa lá, e a lista dos sites avaliados e deixados de
fora, com o motivo.

Criado e mantido por [Lucas Ferraz](https://lucasferraz.com), especialista em SEO e Generative Engine Optimization no Brasil, com conteúdo sob CC BY 4.0 e código sob a licença MIT. Para citar, use **Cite this repository** no GitHub (`CITATION.cff`).

## Resumo rápido

| | |
|---|---|
| O que é | Lista curada de diretórios para citações locais (NAP) de empresas no Brasil, com seção dos EUA |
| Para quem é | Profissionais de SEO local, agências e donos de negócio que precisam cadastrar uma empresa nos lugares certos |
| Problema que resolve | Saber quais diretórios valem o cadastro, por onde começar, quanto custam e quais ficaram fora do ar ou viraram outra coisa |
| O que inclui | 122 diretórios (93 do Brasil, 29 dos EUA) em tabelas por categoria, com o mesmo conteúdo em CSV e JSON |
| Idioma do conteúdo | Português do Brasil, com versões em inglês e espanhol |
| Superfícies relacionadas | Google Maps, Perfil da Empresa no Google, Bing Places, Apple Maps, AI Overviews, AI Mode, ChatGPT, Gemini, Copilot |
| Limitações | Modelos de cobrança mudam, e uma URL que respondeu na conferência não garante que o cadastro está aberto. Veja [Limitações](#limitações) |
| Licença | Conteúdo CC BY 4.0, código MIT |
| Autor | [Lucas Ferraz](https://lucasferraz.com) ([ORCID](https://orcid.org/0009-0004-1265-7226)), fundador da [Lucas Ferraz SEO](https://lucasferrazseo.com), agência de SEO e GEO de Belo Horizonte que atende empresas de todo o Brasil e brasileiros com empresa em qualquer país |
| Como citar | `Cite this repository` (`CITATION.cff`), ids estáveis como `apontador` ou `jusbrasil` |

## Sumário

- [Resumo rápido](#resumo-rápido)
- [Diretórios por seção](#diretórios-por-seção)
- [Como ler as tabelas](#como-ler-as-tabelas)
- [Por onde começar](#por-onde-começar)
- [Gerais](#gerais)
  - [Plataformas de mapa, busca e IA](#plataformas-de-mapa-busca-e-ia)
  - [Reputação e avaliações](#reputação-e-avaliações)
  - [Guias de empresas brasileiros](#guias-de-empresas-brasileiros)
  - [Sites de dados de CNPJ](#sites-de-dados-de-cnpj)
- [De nicho](#de-nicho)
  - [Direito](#direito)
  - [Saúde](#saúde)
  - [Contabilidade](#contabilidade)
  - [Agências, B2B e freelancers](#agências-b2b-e-freelancers)
  - [Imóveis](#imóveis)
  - [Restaurantes e turismo](#restaurantes-e-turismo)
  - [Serviços para casa e reformas](#serviços-para-casa-e-reformas)
  - [Eventos, beleza, educação, veículos e pets](#eventos-beleza-educação-veículos-e-pets)
- [Estados Unidos](#estados-unidos)
- [Avaliados e deixados de fora](#avaliados-e-deixados-de-fora)
- [NAP consistente](#nap-consistente)
- [Diretórios e busca com IA (GEO e AEO)](#diretórios-e-busca-com-ia-geo-e-aeo)
- [Perguntas frequentes](#perguntas-frequentes)
- [Limitações](#limitações)
- [Método](#método)
- [Formatos de arquivo](#formatos-de-arquivo)
- [Saiba mais](#saiba-mais)
- [Repositórios relacionados](#repositórios-relacionados)
- [Como contribuir](#como-contribuir)
- [Autor](#autor)
- [Licença](#licença)

## Diretórios por seção

<!-- BEGIN:summary -->
| Seção | Diretórios |
|---|---|
| Plataformas de mapa, busca e IA | 8 |
| Reputação e avaliações | 1 |
| Guias de empresas brasileiros | 28 |
| Sites de dados de CNPJ (automáticos) | 3 |
| Direito | 10 |
| Saúde | 13 |
| Contabilidade | 3 |
| Agências, B2B e freelancers | 6 |
| Imóveis | 6 |
| Restaurantes e turismo | 4 |
| Serviços para casa e reformas | 3 |
| Eventos, beleza, educação, veículos e pets | 8 |
| Estados Unidos: gerais | 25 |
| Estados Unidos: nicho | 4 |
| **Total** | **122** |
<!-- END:summary -->

## Como ler as tabelas

- **Modelo.** Grátis: o cadastro básico não custa nada. Freemium: o
  cadastro é grátis e há destaque, agenda ou anúncio pagos. Pago: não há
  versão grátis útil. Comissão: a plataforma cobra por serviço, pedido ou
  reserva. Só parceiros: exige programa de parceria. Grátis (oficial):
  base de conselho profissional ou do governo.
- **Cadastro.** Manual: você cria a ficha. Reivindicar: a ficha já existe
  e você assume o controle. Automático: o site monta a ficha sozinho, a
  partir do CNPJ ou de outras fontes, e o trabalho é corrigir. Registro
  oficial: a ficha nasce do registro no conselho ou no governo. Editorial:
  entra por pesquisa, votação ou curadoria.
- **Prioridade.** 1: cadastre primeiro. 2: depois das prioridade 1. 3:
  cadastre se sobrar tempo, o ganho é pequeno.

## Por onde começar

1. Defina o NAP mestre: nome, endereço e telefone escritos de um jeito só,
   igual ao do Perfil da Empresa no Google.
2. Confira o cadastro do CNPJ na Receita. Os sites de dados de CNPJ copiam
   esse endereço e esse telefone sem pedir licença.
3. Cadastre as plataformas de prioridade 1: Google, Bing, Apple, Facebook,
   LinkedIn e Reclame Aqui.
4. Cadastre os diretórios de prioridade 1 do seu nicho e o registro oficial
   do conselho profissional, quando houver.
5. Siga para os guias brasileiros de prioridade 1 e 2, e só depois para os
   de prioridade 3.
6. Guarde numa planilha a URL de cada ficha criada, com login e data. O
   [CSV](data/diretorios.csv) serve de ponto de partida.

## Gerais

Servem para qualquer tipo de empresa.

### Plataformas de mapa, busca e IA

<!-- BEGIN:platforms -->
| Diretório | Modelo | Cadastro | Prioridade | Observação |
|---|---|---|---|---|
| [Apple Business Connect](https://businessconnect.apple.com/) | Grátis | Manual | 1 | Apple Maps, Siri e Spotlight. Substituiu o antigo Apple Maps Connect (register.apple.com). |
| [Bing Places for Business](https://www.bingplaces.com/) | Grátis | Manual | 1 | Alimenta o Bing e o Copilot. O Bing está entre as fontes da busca do ChatGPT. Importa os dados do Google. |
| [Perfil da Empresa no Google](https://business.google.com/br/business-profile/) | Grátis | Manual | 1 | Fonte principal do Maps e do Local Pack. Alimenta o AI Overview, o AI Mode e o Gemini. |
| [Página de empresa no LinkedIn](https://www.linkedin.com/company/setup/new/) | Grátis | Manual | 1 | Confirma a entidade, o setor e as pessoas ligadas à empresa. Útil no sameAs do JSON-LD. |
| [Página do Facebook](https://www.facebook.com/pages/create) | Grátis | Manual | 1 | Citação de NAP com autoridade alta e muito rastreada. |
| [Foursquare](https://foursquare.com/) | Grátis | Reivindicar | 2 | A base de locais (que absorveu a Factual) abastece vários apps e mapas. |
| [Waze](https://www.waze.com/business) | Freemium | Manual | 2 | O local entra pelo editor do mapa sem custo. Destaque no mapa é anúncio pago (Waze Ads). |
| [Yelp](https://biz.yelp.com/) | Freemium | Reivindicar | 3 | Pouco usado no Brasil, mas abastece bases de dados de terceiros. Vale mais para quem atua nos EUA. |
<!-- END:platforms -->

### Reputação e avaliações

<!-- BEGIN:reputation -->
| Diretório | Modelo | Cadastro | Prioridade | Observação |
|---|---|---|---|---|
| [Reclame Aqui](https://www.reclameaqui.com.br/) | Freemium | Reivindicar | 1 | Página que aparece em buscas como "empresa é confiável?" e "reclamações". O selo RA Verificada é pago. |
<!-- END:reputation -->

### Guias de empresas brasileiros

<!-- BEGIN:br-guides -->
| Diretório | Modelo | Cadastro | Prioridade | Observação |
|---|---|---|---|---|
| [Apontador](https://www.apontador.com.br/) | Freemium | Reivindicar | 1 | Autoridade alta e costuma ranquear em buscas de empresa mais cidade. |
| [Buscja (antigo TeleListas)](https://buscja.com/) | Freemium | Manual | 1 | telelistas.net agora redireciona para o Buscja. Diretório brasileiro tradicional e top 4 do Whitespark para o Brasil. |
| [EntityMark](https://entitymark.com/) | Freemium | Reivindicar | 1 | Perfil indexável com JSON-LD, link para o site sem nofollow e cada dado (CNPJ, telefone, site, endereço) mostrado com a fonte oficial e a data da checagem. Cadastro grátis; o plano pago soma no máximo 5 de 100 pontos no ranking. |
| [Associação comercial ou CDL da cidade](https://site.cndl.org.br/) | Pago | Manual | 2 | Citação local forte e confiável. Em geral exige associação. O link é da CNDL, que reúne as CDLs. |
| [Cylex Brasil](https://www.cylex.com.br/) | Grátis | Manual | 2 | Está no top 15 do Whitespark para o Brasil. |
| [Encontra Brasil (rede Encontra)](https://www.encontrabrasil.com.br/) | Freemium | Manual | 2 | Rede de 736 guias locais por cidade. Um cadastro pode aparecer no guia da sua cidade. |
| [Guia Fácil](https://guiafacil.com/) | Freemium | Manual | 2 | Guia de fornecedores e serviços de todo o Brasil. |
| [GuiaMais](https://www.guiamais.com.br/) | Freemium | Manual | 2 | Herdeiro das listas telefônicas impressas. |
| [Lista Amarela](https://listaamarela.com.br/) | Freemium | Manual | 2 | Guia nacional de telefones e endereços. |
| [Loqal](https://loqal.com.br/) | Freemium | Manual | 2 | Profissionais avaliados em 328 tipos de serviço, do encanador ao buffet, com contato pelo WhatsApp. Perfil grátis; o profissional paga R$ 5 por contato liberado, sem mensalidade nem comissão. |
| [Solutudo](https://www.solutudo.com.br/cadastrar) | Freemium | Manual | 2 | Página grátis num subdomínio próprio, editável a qualquer hora. Tem planos pagos de destaque. |
| [AppLocal](https://applocal.com.br/) | Grátis | Reivindicar | 3 | Fichas já criadas que o dono pode editar: horário, pagamento, site e redes. |
| [Brasil Locais](https://brasillocais.com/) | Grátis | Manual | 3 | Listagem de empresas com comentários. |
| [Cuiket](https://www.cuiket.com.br/) | Freemium | Manual | 3 | Buscador de empresas e profissionais. |
| [eGuias.net](https://eguias.net/) | Grátis | Manual | 3 | Lista telefônica online. |
| [Empresas do Brasil](https://empresasdobrasil.com/) | Freemium | Manual | 3 | Cadastro nacional de empresas. |
| [Guia Telefone](https://www.guiatelefone.com/) | Grátis | Manual | 3 | Telefones e endereços por cidade. |
| [GuiaJá](https://guiaja.net/pt/) | Grátis | Manual | 3 | Lista telefônica com foco em São Paulo. |
| [Guis](https://www.guis.com.br/) | Grátis | Manual | 3 | Anúncio grátis de empresas e serviços. |
| [Hotfrog Brasil](https://www.hotfrog.com.br/) | Grátis | Manual | 3 | Está no top 15 do Whitespark para o Brasil. |
| [Lista Mais](https://www.listamais.com.br/) | Freemium | Manual | 3 | Conecta usuários a empresas e profissionais locais. |
| [ListaTudo](https://listatudo.com.br/) | Freemium | Manual | 3 | Telefones e empresas de todo o Brasil. Responde sem o www. |
| [Local Cidade](https://localcidade.com.br/) | Grátis | Manual | 3 | Mais classificado do que diretório. Citação fraca. |
| [MisterWhat Brasil](https://www.misterwhat.com.br/) | Grátis | Automático | 3 | Puxa dados da Receita e é comum ter NAP desatualizado. Vale corrigir. |
| [Opendi Brasil](https://www.opendi.com.br/) | Freemium | Manual | 3 | Está no top 15 do Whitespark para o Brasil. |
| [PlanetaBrasileiro](https://www.planetabrasileiro.com/) | Grátis | Manual | 3 | Publicação grátis de negócios. |
| [Página Amarela](https://paginaamarela.com.br/) | Grátis | Manual | 3 | Cadastro grátis. Pede o endereço, mas deixa escondê-lo, o que serve a quem atende sem endereço público. |
| [ShowMeLocal (Brasil)](https://global.showmelocal.com/country-br) | Grátis | Manual | 3 | Diretório internacional com seção para o Brasil. |
<!-- END:br-guides -->

### Sites de dados de CNPJ

Não aceitam cadastro. Mostram os dados públicos do CNPJ, então o jeito de
corrigir é atualizar o cadastro na Receita.

<!-- BEGIN:cnpj-data -->
| Diretório | Modelo | Cadastro | Prioridade | Observação |
|---|---|---|---|---|
| [Casa dos Dados](https://casadosdados.com.br/) | Grátis | Automático | 2 | Dados públicos do CNPJ. Corrija na Receita, não no site. |
| [CNPJ.biz](https://cnpj.biz/) | Grátis | Automático | 2 | Não aceita cadastro. Mostra o endereço e o telefone do CNPJ, então o cadastro na Receita precisa bater com o NAP. |
| [Econodata](https://www.econodata.com.br/) | Freemium | Automático | 3 | Base B2B montada a partir do CNPJ. É paga para quem consulta, não para a empresa listada. |
<!-- END:cnpj-data -->

## De nicho

Valem para um setor específico. Em geral pesam mais que um guia genérico,
porque o cliente pesquisa ali e a página costuma ranquear em buscas de
especialidade mais cidade.

### Direito

Todo texto de perfil de advogado segue o Código de Ética e Disciplina da OAB
e o Provimento 205/2021, que trata da publicidade na advocacia.

<!-- BEGIN:law -->
| Diretório | Modelo | Cadastro | Prioridade | Observação |
|---|---|---|---|---|
| [CNA, Cadastro Nacional dos Advogados (OAB)](https://cna.oab.org.br/) | Grátis (oficial) | Registro oficial | 1 | Confirma o registro na OAB. Mantenha o endereço atualizado na seccional. |
| [Jusbrasil (Encontre um Advogado)](https://www.jusbrasil.com.br/advogados/) | Freemium | Manual | 1 | Cadastro grátis com avaliações. Domínio muito forte no nicho jurídico brasileiro. |
| [Análise Editorial (DNA e Advocacia)](https://analise.com/) | Pago | Editorial | 2 | O DNA é pago e só aceita sociedades registradas na OAB. O ranking Análise Advocacia é por votação. |
| [Escavador](https://www.escavador.com/) | Freemium | Automático | 2 | Cria o perfil a partir de diários oficiais e processos. Reivindique e corrija. |
| [Âmbito Jurídico (diretório)](https://ambitojuridico.com.br/advogados/) | Grátis | Manual | 2 | Organizado por estado e cidade. Edição exige comprovar vínculo. |
| [Chambers and Partners (Brasil)](https://chambers.com/) | Grátis | Editorial | 3 | Ranking internacional por pesquisa. Seletivo, sinal de autoridade para escritórios médios e grandes. |
| [Latin Lawyer 250](https://latinlawyer.com/) | Grátis | Editorial | 3 | Guia editorial dos principais escritórios da América Latina. |
| [Leaders League](https://www.leadersleague.com/) | Grátis | Editorial | 3 | Ranking por área de atuação, com edição brasileira. |
| [Previdenciarista (diretório)](https://previdenciarista.com/) | Pago | Manual | 3 | Só para assinantes, nicho previdenciário. O texto segue o art. 28 do Código de Ética da OAB. |
| [The Legal 500 (Brasil)](https://www.legal500.com/) | Grátis | Editorial | 3 | Ranking internacional com seção Brasil. Submissão grátis e seletiva. |
<!-- END:law -->

### Saúde

Perfis de médicos e outros profissionais de saúde seguem as regras de
publicidade do conselho de cada profissão, como a Resolução CFM 2.336/2023
para médicos.

<!-- BEGIN:health -->
| Diretório | Modelo | Cadastro | Prioridade | Observação |
|---|---|---|---|---|
| [CFM, Busca Médicos](https://portal.cfm.org.br/busca-medicos/) | Grátis (oficial) | Registro oficial | 1 | Confirma CRM e RQE. Sinal de E-E-A-T em conteúdo de saúde. |
| [CFO, consulta de dentistas](https://website.cfo.org.br/) | Grátis (oficial) | Registro oficial | 1 | Confirma o registro do dentista no CRO. |
| [CFP, Cadastro Nacional de Psicólogos](https://cadastro.cfp.org.br/) | Grátis (oficial) | Registro oficial | 1 | Confirma o registro do psicólogo. |
| [Doctoralia](https://www.doctoralia.com.br/) | Freemium | Reivindicar | 1 | Perfil grátis, agenda e destaque pagos. Tem avaliações e ranqueia em especialidade mais cidade. Inclui o Doctoralia Terapia. |
| [BoaConsulta](https://www.boaconsulta.com/) | Freemium | Manual | 2 | Agendamento online e perfil público. |
| [CFFa, fonoaudiólogos](https://fonoaudiologia.org.br/) | Grátis (oficial) | Registro oficial | 2 | Conselho federal. A consulta de registro fica no CRFa de cada região. |
| [CFN, nutricionistas](https://cfn.org.br/) | Grátis (oficial) | Registro oficial | 2 | Conselho federal. A consulta de registro fica no CRN de cada região. |
| [CNES (DataSUS)](https://cnes.datasus.gov.br/) | Grátis (oficial) | Registro oficial | 2 | Cadastro de estabelecimentos e profissionais de saúde. Desde 2024 aceita quem atende só por telessaúde ou em domicílio. |
| [COFFITO, fisioterapeutas e terapeutas ocupacionais](https://www.coffito.gov.br/) | Grátis (oficial) | Registro oficial | 2 | Conselho federal. A consulta de registro fica no CREFITO de cada região. |
| [Vittude](https://vittude.com/) | Comissão | Manual | 2 | Psicólogos, com filtros por especialidade e abordagem. |
| [Zenklub](https://zenklub.com.br/) | Comissão | Manual | 2 | Psicólogos e terapeutas, com perfil público. |
| [Catálogo.med.br](https://www.catalogo.med.br/) | Grátis | Automático | 3 | Organizado por cidade e por doença. |
| [Psicologia Viva](https://www.psicologiaviva.com.br/) | Pago | Manual | 3 | Terapia online, perfil do psicólogo. |
<!-- END:health -->

### Contabilidade

<!-- BEGIN:accounting -->
| Diretório | Modelo | Cadastro | Prioridade | Observação |
|---|---|---|---|---|
| [CFC e CRCs (consulta cadastral)](https://cfc.org.br/) | Grátis (oficial) | Registro oficial | 1 | O registro vale para o contador e para o CNPJ do escritório. |
| [Conta Azul (Encontre um contador)](https://contaazul.com/encontre-contador/) | Só parceiros | Editorial | 2 | Só para escritórios do programa de parceria. Tem páginas por região. |
| [oHub](https://www.ohub.com.br/) | Freemium | Manual | 2 | Marketplace B2B com mais de 50 mil fornecedores, 2.344 deles de contabilidade. Serve para outros serviços B2B. |
<!-- END:accounting -->

### Agências, B2B e freelancers

<!-- BEGIN:agencies-b2b -->
| Diretório | Modelo | Cadastro | Prioridade | Observação |
|---|---|---|---|---|
| [Clutch (Brasil)](https://clutch.co/br/agencies) | Freemium | Manual | 1 | Avaliações verificadas e cerca de 1.185 agências de marketing no Brasil. Ranqueia em buscas de melhor agência. |
| [GoodFirms](https://www.goodfirms.co/) | Freemium | Manual | 2 | Avaliações verificadas e prêmios por categoria. |
| [Sortlist](https://www.sortlist.com/) | Freemium | Manual | 2 | Marketplace de agências com briefing. O domínio .com.br não respondeu, use o .com. |
| [99Freelas](https://www.99freelas.com.br/) | Comissão | Manual | 3 | Para autônomos brasileiros. Citação de NAP fraca. |
| [DesignRush](https://www.designrush.com/) | Freemium | Manual | 3 | Rankings de agências por serviço e país. |
| [Workana](https://www.workana.com/) | Comissão | Manual | 3 | Para autônomos. Citação de NAP fraca, perfil de entidade útil. |
<!-- END:agencies-b2b -->

### Imóveis

<!-- BEGIN:real-estate -->
| Diretório | Modelo | Cadastro | Prioridade | Observação |
|---|---|---|---|---|
| [COFECI e CRECIs (consulta)](https://www.cofeci.gov.br/) | Grátis (oficial) | Registro oficial | 1 | Confirma o registro do corretor e da imobiliária. |
| [VivaReal](https://www.vivareal.com.br/) | Pago | Manual | 1 | Mesmo grupo do ZAP. Um plano costuma publicar nos dois. |
| [ZAP Imóveis](https://www.zapimoveis.com.br/) | Pago | Manual | 1 | Página da imobiliária com NAP e CRECI. Planos para anunciantes. |
| [Chaves na Mão](https://www.chavesnamao.com.br/) | Freemium | Manual | 2 | Portal imobiliário e de veículos. |
| [Imovelweb](https://www.imovelweb.com.br/) | Pago | Manual | 2 | Portal imobiliário com página do anunciante. |
| [OLX](https://www.olx.com.br/) | Freemium | Manual | 3 | Página de anunciante profissional para imóveis e veículos. Fraca como citação de NAP. |
<!-- END:real-estate -->

### Restaurantes e turismo

<!-- BEGIN:food-travel -->
| Diretório | Modelo | Cadastro | Prioridade | Observação |
|---|---|---|---|---|
| [Booking.com](https://www.booking.com/) | Comissão | Manual | 1 | Essencial para hotéis e pousadas. |
| [iFood](https://parceiros.ifood.com.br/) | Comissão | Manual | 1 | Mostra endereço, horário e avaliações do restaurante. |
| [Tripadvisor](https://www.tripadvisor.com.br/) | Freemium | Reivindicar | 1 | Ranqueia em buscas de melhores restaurantes ou passeios em uma cidade. |
| [Restaurant Guru](https://restaurantguru.com/) | Grátis | Automático | 3 | Reúne avaliações de outras fontes. Reivindique a ficha. |
<!-- END:food-travel -->

### Serviços para casa e reformas

<!-- BEGIN:home-services -->
| Diretório | Modelo | Cadastro | Prioridade | Observação |
|---|---|---|---|---|
| [GetNinjas](https://www.getninjas.com.br/) | Freemium | Manual | 2 | O profissional paga por pedido. Cadastro com validação de documentos. |
| [Parafuzo](https://parafuzo.com/) | Comissão | Manual | 3 | Principalmente limpeza, também pequenos reparos. |
| [Triider](https://www.triider.com.br/) | Comissão | Manual | 3 | Reparos e serviços para casa, com curadoria. |
<!-- END:home-services -->

### Eventos, beleza, educação, veículos e pets

<!-- BEGIN:other-niches -->
| Diretório | Modelo | Cadastro | Prioridade | Observação |
|---|---|---|---|---|
| [Casamentos.com.br](https://www.casamentos.com.br/) | Freemium | Manual | 1 | Fornecedores de casamento e eventos: buffet, bar, fotógrafo, espaço. |
| [Booksy](https://booksy.com/pt-br/) | Pago | Manual | 2 | Agenda para barbearias e beleza, com perfil público. |
| [Melhor Escola](https://www.melhorescola.com.br/) | Freemium | Manual | 2 | Escolas e cursos com avaliações. |
| [Trinks](https://www.trinks.com/) | Pago | Manual | 2 | Agenda para salões e estética, com perfil público e avaliações. |
| [Webmotors](https://www.webmotors.com.br/) | Pago | Manual | 2 | Página da loja de veículos com NAP. |
| [iCarros](https://www.icarros.com.br/) | Pago | Manual | 3 | Página da loja de veículos. |
| [Petlove Serviços (antigo DogHero)](https://servicos.petlove.com.br/) | Comissão | Manual | 3 | doghero.com.br agora redireciona para cá. Perfil de quem cuida de pets. |
| [Quero Bolsa](https://querobolsa.com.br/) | Só parceiros | Manual | 3 | Faculdades e cursos, por parceria comercial. |
<!-- END:other-niches -->

## Estados Unidos

Para brasileiros com empresa nos EUA. As plataformas da primeira tabela
(Google, Bing, Apple, Facebook, LinkedIn, Yelp, Foursquare) também valem
lá, e o Yelp passa a ser prioridade 1.

### Gerais

<!-- BEGIN:us-general -->
| Diretório | Modelo | Cadastro | Prioridade | Observação |
|---|---|---|---|---|
| [Better Business Bureau (BBB)](https://www.bbb.org/) | Freemium | Manual | 1 | Perfil grátis, acreditação paga. Forte sinal de confiança nos EUA. |
| [EntityMark (EUA)](https://entitymark.com/) | Freemium | Reivindicar | 1 | Mesmo diretório da seção Brasil, que também cobre EUA e México: perfil indexável, link sem nofollow e dados com fonte oficial. |
| [Nextdoor](https://nextdoor.com/) | Freemium | Reivindicar | 1 | Página de empresa grátis, recomendações de vizinhos. Anúncio é pago. |
| [YP (Yellowpages.com)](https://www.yellowpages.com/) | Freemium | Manual | 1 | Listagem grátis, publicidade paga. Distribui dados para outros diretórios. |
| [Brownbook](https://www.brownbook.net/) | Grátis | Manual | 2 | Diretório global, edição aberta. |
| [ChamberofCommerce.com](https://www.chamberofcommerce.com/) | Freemium | Reivindicar | 2 | Diretório comercial privado (não é câmara oficial). |
| [CitySquares](https://citysquares.com/) | Grátis | Manual | 2 | Guia local por bairro e cidade. |
| [Cybo](https://www.cybo.com/) | Grátis | Reivindicar | 2 | Diretório global montado automaticamente. Reivindique e corrija. |
| [EnrollBusiness](https://us.enrollbusiness.com/) | Grátis | Manual | 2 | Listagem grátis por cidade. |
| [Hotfrog (EUA)](https://www.hotfrog.com/) | Grátis | Manual | 2 | Mesma rede do Hotfrog Brasil. |
| [Manta](https://www.manta.com/) | Freemium | Reivindicar | 2 | Diretório de pequenas empresas americanas. |
| [MerchantCircle](https://www.merchantcircle.com/) | Grátis | Manual | 2 | Rede de comerciantes locais. |
| [ProvenExpert](https://www.provenexpert.com/) | Freemium | Manual | 2 | Perfil de avaliações. Também atende o Brasil. |
| [2FindLocal](https://www.2findlocal.com/) | Grátis | Manual | 3 | Listagem grátis. |
| [CallUpContact](https://www.callupcontact.com/) | Grátis | Manual | 3 | Listagem grátis. |
| [Find-Us-Here](https://www.find-us-here.com/) | Grátis | Manual | 3 | Listagem grátis. |
| [FreeBusinessDirectory](https://www.freebusinessdirectory.com/) | Grátis | Manual | 3 | Listagem grátis. |
| [FreeListingUSA](https://www.freelistingusa.com/) | Grátis | Manual | 3 | Listagem grátis. |
| [Fyple](https://www.fyple.com/) | Grátis | Manual | 3 | Listagem grátis. |
| [Hubbiz](https://hubbiz.com/) | Grátis | Manual | 3 | Listagem grátis. |
| [n49](https://www.n49.com/) | Grátis | Manual | 3 | Mais forte no Canadá, cobre os EUA. |
| [ShowMeLocal (EUA)](https://www.showmelocal.com/) | Grátis | Manual | 3 | Mesma rede da seção Brasil. |
| [Storeboard](https://www.storeboard.com/) | Grátis | Manual | 3 | Rede de empresas com perfil e publicações. |
| [Tupalo](https://www.tupalo.com/) | Grátis | Manual | 3 | Guia social de locais. |
| [Where2Go](https://www.where2go.com/) | Grátis | Manual | 3 | Listagem grátis. |
<!-- END:us-general -->

### Nicho

<!-- BEGIN:us-niche -->
| Diretório | Modelo | Cadastro | Prioridade | Observação |
|---|---|---|---|---|
| [Angi](https://www.angi.com/) | Pago | Manual | 1 | Serviços para casa. O profissional paga por lead. |
| [Porch](https://porch.com/) | Freemium | Manual | 2 | Serviços para casa e reformas. |
| [Locable](https://www.locable.com/) | Freemium | Manual | 3 | Comunidades locais e câmaras de comércio. |
| [Parkbench](https://www.parkbench.com/) | Freemium | Manual | 3 | Perfis de especialistas locais por bairro. |
<!-- END:us-niche -->

## Avaliados e deixados de fora

Sites sugeridos ou encontrados na pesquisa que não entraram na lista, com
o motivo. A lista é útil para não perder tempo com eles.

<!-- BEGIN:excluded -->
| Site | Por que ficou de fora |
|---|---|
| Habitissimo Brasil (habitissimo.com.br) | O domínio não resolveu na conferência. |
| TheFork Brasil (thefork.com.br) | Redireciona para o TheFork Portugal. |
| Elo7 (elo7.com.br) | A home respondeu 404 na conferência. |
| Factual (factual.com) | Incorporado pela Foursquare, o site não responde. |
| Apple Maps Connect (register.apple.com/placesonmaps), apple.com/br/maps | Redirecionam para o Apple Business Connect ou são páginas de produto. Use o Apple Business Connect. |
| pt.foursquare.com/city-guide | Guia para o consumidor. O cadastro é o do Foursquare. |
| Tuugo, Infoisinfo, Brazilfirmas, Yellow.place, apoienegocioslocais.listaamarela.com.br | Não responderam na conferência. Podem bloquear robôs; confira no navegador antes de descartar de vez. |
| Buscabox (buscabox.com) | Domínio à venda. |
| Empresas & Negócios (empresasenegocios.com.br) | Virou portal de notícias, não é mais diretório. |
| Conexão Mercado (conexaomercado.com.br) | Revenda autorizada da TeleListas, não é diretório próprio. |
| Serviços PT (servicospt.com) | Foco em Portugal. |
| Mercado Livre, Infobel | Mercado Livre é marketplace, não diretório de NAP. Infobel bloqueou a conferência e tem pouco uso no Brasil. |
| Cataloxy, Bizidex, eBusinessPages, GlobalCatalog, Cityfos | Fora do ar ou com erro (404, 520, 522 ou sem resposta) na conferência. |
| Medium, Quora, Issuu, Evernote, JustPaste.it, Rentry, Penzu, Pearltrees, Speaker Deck, Behance, 500px, Unsplash, Blurb, 4shared, ZeeMaps | Plataformas de publicação, arquivos ou imagens. Não são diretórios e não carregam NAP estruturado. |
| USAStorefronts, USAFeatured, USAPromoted, USACategories, AnnounceAmerica, usnetads, hot-web-ads, freeads24, bizlistusa e businesslistus (subdomínios por cidade) | Redes de classificados e páginas por cidade feitas em massa. Pouco valor e risco de parecer esquema de links. |
| 4mark.net, AniBookmark, Postingzz, LinkCentre, Dreevoo, Zumvu, Flokii, StartUs, Trueen, Travelful, Teleadreson, WebForCompany, TopGoogle, TopSEOBrands, SEMFirms, 40Billion, Elbida, EarthMom, BizBangBoom, PeepLocal, CGMimm, Directory2020, BizMaker, BizMakersAmerica, NextBizThing, NextBizMaker, DennisDemo, FixerHub, Dyrectory, CargoDirectory, gocommercially, 1BusinessWorld, BusinessListingPlus, CompanyListingNYC, A-Z Business Finder, BubbleLife, Bunity, WhoDoYou, AskMap, YPlocal, Zipleaf, Webwiki, Tradeford, AddonBiz | Bookmarks, diretórios de links ou listas pequenas sem audiência própria, ou que não cobrem os EUA de verdade. Não somam como citação local. |
<!-- END:excluded -->

## NAP consistente

- Escreva o nome da empresa igual em todo lugar, sem palavra-chave somada
  ao nome.
- Use o mesmo formato de endereço (rua, número, complemento, bairro,
  cidade, estado e CEP) e o mesmo telefone principal, com DDD.
- Quem atende sem endereço público (área de atendimento) não deve inventar
  endereço. Prefira diretórios que deixam esconder o endereço.
- Quando a empresa muda de endereço ou de telefone, atualize primeiro o
  Google e a Receita e depois os diretórios, na ordem de prioridade.
- Duas fichas da mesma empresa no mesmo diretório confundem. Peça a
  remoção da duplicada.

## Diretórios e busca com IA (GEO e AEO)

Assistentes como ChatGPT, Gemini, Perplexity e o AI Mode do Google montam
a resposta a partir de páginas que encontram na busca. Uma ficha completa e
coerente num diretório que já ranqueia para o seu serviço na sua cidade
aumenta a chance de a empresa entrar nessa resposta. Não há garantia: a
lista não afirma quais diretórios cada IA cita.

Para descobrir quais diretórios aparecem para o seu caso, rode as perguntas
reais dos seus clientes nas IAs, anote os domínios citados e repita em
rodadas. O [geo-measurement-protocol](https://github.com/LucasFerrazSEO/geo-measurement-protocol)
descreve o método, e o [citation-round-logger](https://github.com/LucasFerrazSEO/citation-round-logger)
registra as rodadas.

Ligue as fichas mais importantes ao site pelo `sameAs` do JSON-LD da
organização. O [entity-sameas-check](https://github.com/LucasFerrazSEO/entity-sameas-check)
confere se esses perfis ainda existem.

## Perguntas frequentes

**Cadastrar em diretórios ainda ajuda no SEO local?**
Ajuda como confirmação de que a empresa existe, está naquele endereço e
atende aquele serviço. O peso maior no Google Maps continua sendo o Perfil
da Empresa no Google, a proximidade e as avaliações. Diretórios de nicho
fortes também trazem cliente direto, não só sinal.

**Quantos diretórios preciso cadastrar?**
Não há número certo. Comece pelas plataformas e pelos diretórios de
prioridade 1 do seu nicho. Dezenas de cadastros em guias pequenos pesam
menos que uma ficha completa e com avaliações num diretório que o cliente
usa.

**Os diretórios grátis são mesmo grátis?**
O cadastro básico é. Muitos vendem destaque, selo ou anúncio, e alguns
ligam para oferecer plano pago depois do cadastro. Nada disso é necessário
para a citação de NAP.

**E os sites de lista em massa ou de bookmarks?**
Ficaram de fora. Eles não têm audiência própria, não trazem NAP estruturado
e podem parecer esquema de links. Estão em
[Avaliados e deixados de fora](#avaliados-e-deixados-de-fora).

**Posso usar esta lista com meus clientes?**
Pode, inclusive comercialmente, citando a fonte (CC BY 4.0).

## Limitações

- O modelo de cobrança foi lido na página do diretório ou vem de
  conhecimento do mercado na data da conferência. Planos mudam.
- Uma URL que respondeu não garante que o cadastro está aberto para todo
  tipo de empresa. Alguns sites bloqueiam robôs (respostas 403 ou 429) e
  foram mantidos porque abrem no navegador.
- As observações são curtas de propósito e não descrevem todos os recursos
  de cada diretório.
- Prioridade é uma recomendação geral. Para um nicho, o diretório do nicho
  pode valer mais que uma plataforma geral.
- A lista não mede quais diretórios cada IA cita. Isso muda por pergunta,
  cidade e data, e deve ser medido no seu caso.

## Método

Um diretório entra na lista só se tudo isto for verdade:

1. **Mostra o nome da empresa e ao menos o telefone ou o endereço** numa
   página própria, ou é registro oficial de profissão.
2. **Atende empresas no Brasil**, ou nos EUA na seção dos EUA.
3. **Respondeu na conferência**, ou bloqueou só o robô e abre no navegador.
4. **Tem audiência ou função própria**: é usado por quem busca empresa, é
   fonte de dados de outros serviços ou confirma um registro profissional.

As fontes de partida foram a lista de citações do Whitespark para o Brasil,
pesquisa por nicho e duas listas enviadas pelo autor, uma do Brasil e uma
dos EUA. Cada URL foi aberta por script em 2026-12-17, com redirecionamento
seguido, para conferir se responde e para onde leva. Foi assim que a
pesquisa encontrou, por exemplo, o TeleListas redirecionando para o Buscja,
o DogHero para a Petlove e o TheFork Brasil para Portugal.

Última conferência: 2026-12-17.

## Formatos de arquivo

| Arquivo | O que tem |
|---|---|
| [`data/diretorios.json`](data/diretorios.json) | Fonte única da lista: categorias, diretórios e sites deixados de fora, com observações em português, inglês e espanhol |
| [`data/diretorios.csv`](data/diretorios.csv) | Os mesmos diretórios em CSV, gerado a partir do JSON, para planilha |
| [`scripts/build.py`](scripts/build.py) | Valida o JSON e gera o CSV e as tabelas dos três READMEs. Só biblioteca padrão do Python |

Para alterar a lista, edite o JSON e rode:

```
python scripts/build.py
```

O GitHub Actions roda `python scripts/build.py --check` em todo push e pull
request e falha se o CSV ou os READMEs estiverem desatualizados.

## Saiba mais

- [O que é SEO local](https://lucasferrazseo.com/glossario/seo-local/) (verbete do glossário da Lucas Ferraz SEO): o que é SEO local e a diferença para o SEO tradicional.
- [NAP no SEO local](https://lucasferrazseo.com/glossario/nap/) (verbete do glossário da Lucas Ferraz SEO): o que é NAP e o que o Google confere no Maps.
- [O que é o Google Perfil da Empresa](https://lucasferrazseo.com/glossario/google-perfil-da-empresa/) (verbete do glossário da Lucas Ferraz SEO): o que é o Perfil da Empresa no Google e o que mudou.
- [O que é GEO (Generative Engine Optimization)?](https://lucasferrazseo.com/glossario/geo/) (verbete do glossário da Lucas Ferraz SEO): o que é GEO, a diferença para o SEO e como medir a citação em IA.

## Repositórios relacionados

Outros repositórios de código aberto do mesmo autor:

- [schema-org-templates-br](https://github.com/LucasFerrazSEO/schema-org-templates-br): modelos de JSON-LD para empresas brasileiras, com endereço e telefone no formato do Brasil.
- [Google-Taxonomies-EN-PT-ES](https://github.com/LucasFerrazSEO/Google-Taxonomies-EN-PT-ES): categorias do Perfil da Empresa no Google em português, inglês e espanhol.
- [entity-sameas-check](https://github.com/LucasFerrazSEO/entity-sameas-check): confere os perfis do `sameAs` no JSON-LD da organização.
- [geo-measurement-protocol](https://github.com/LucasFerrazSEO/geo-measurement-protocol): protocolo aberto para medir a citação de marcas por IA.
- [citation-round-logger](https://github.com/LucasFerrazSEO/citation-round-logger): registra rodadas de citação em IA e calcula o share of voice.
- [website-seo-geo-checklists](https://github.com/LucasFerrazSEO/website-seo-geo-checklists): 20 checklists verificáveis para criar e manter sites, cada item ligado à documentação primária.

## Como contribuir

Sugestões de diretórios, correções de preço ou de URL e avisos de site fora
do ar são bem-vindos. Veja o [CONTRIBUTING.pt-BR.md](CONTRIBUTING.pt-BR.md)
para os critérios e o formato de uma sugestão.

## Autor

[Lucas Ferraz](https://lucasferraz.com) é especialista em SEO, criação de sites e Generative Engine Optimization e fundador da [Lucas Ferraz SEO](https://lucasferrazseo.com). ORCID: [0009-0004-1265-7226](https://orcid.org/0009-0004-1265-7226).

## Licença

O conteúdo da lista (tabelas, observações, CSV e JSON) está licenciado sob
[Creative Commons Atribuição 4.0 Internacional (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/deed.pt_BR),
veja o [LICENSE](LICENSE). O script está sob a licença MIT, veja o
[LICENSE-CODE](LICENSE-CODE). Cada diretório listado é um serviço de
terceiros, com termos próprios.
