[English](README.md) · [Português (Brasil)](README.pt-BR.md) · **Español**

# diretorios-seo-local

[![Contenido: CC BY 4.0](https://img.shields.io/badge/Contenido-CC%20BY%204.0-lightgrey.svg)](LICENSE) [![Código: MIT](https://img.shields.io/badge/C%C3%B3digo-MIT-yellow.svg)](LICENSE-CODE) [![validate](https://github.com/LucasFerrazSEO/diretorios-seo-local/actions/workflows/validate.yml/badge.svg)](https://github.com/LucasFerrazSEO/diretorios-seo-local/actions/workflows/validate.yml)

Lista curada de **directorios brasileños para SEO local**, citas NAP
(nombre, dirección y teléfono), AEO y GEO. Los directorios están separados
en **generales** (plataformas de mapas, guías de empresas, reputación, datos
de CNPJ) y **de nicho** (derecho, salud, contabilidad, agencias, inmuebles,
restaurantes, servicios para el hogar y otros). Cada uno trae enlace, modelo
de cobro (gratis, freemium, de pago, comisión), tipo de alta (manual,
reclamar, automático, registro oficial, editorial), prioridad de 1 a 3 y una
observación corta. También hay secciones de **Estados Unidos, Reino Unido, España,
Portugal, México, Argentina, Chile, Alemania, Francia, Italia, Canadá, Japón y Paraguay**, para brasileños con empresa allí, una
de **directorios para blogs** y la lista de sitios evaluados y descartados,
con el motivo.

Creado y mantenido por [Lucas Ferraz](https://lucasferraz.com), especialista en SEO y Generative Engine Optimization en Brasil, con contenido bajo CC BY 4.0 y código bajo la licencia MIT. Para citarlo, usa **Cite this repository** en GitHub (`CITATION.cff`).

## De un vistazo

| | |
|---|---|
| Qué es | Lista curada de directorios para citas locales (NAP) de empresas en Brasil, con secciones de EE. UU., Reino Unido, España, Portugal, México, Argentina, Chile, Alemania, Francia, Italia, Canadá, Japón y Paraguay, y directorios para blogs |
| Para quién es | Profesionales de SEO local, agencias y dueños de negocio que necesitan dar de alta una empresa en los lugares correctos |
| Problema que resuelve | Saber qué directorios valen el alta, por dónde empezar, cuánto cuestan y cuáles quedaron fuera de línea o se convirtieron en otra cosa |
| Qué incluye | 326 directorios en tablas por categoría: 93 de Brasil, 29 de EE. UU., 29 del Reino Unido, 23 de Alemania, 23 de Canadá, 22 de Francia, 19 de Italia, 18 de España, 15 de Portugal, 14 de Japón, 11 de México, 9 de Argentina, 9 de Chile, 5 de Paraguay y 7 para blogs, con el mismo contenido en CSV y JSON |
| Idioma del contenido | Portugués de Brasil, con versiones en inglés y español |
| Superficies relacionadas | Google Maps, Perfil de Empresa de Google, Bing Places, Apple Maps, AI Overviews, AI Mode, ChatGPT, Gemini, Copilot |
| Limitaciones | Los modelos de cobro cambian, y una URL que respondió no garantiza que el alta esté abierta. Ver [Limitaciones](#limitaciones) |
| Licencia | Contenido CC BY 4.0, código MIT |
| Autor | [Lucas Ferraz](https://lucasferraz.com) ([ORCID](https://orcid.org/0009-0004-1265-7226)), fundador de [Lucas Ferraz SEO](https://lucasferrazseo.com), una agencia de SEO y GEO con sede en Belo Horizonte, Brasil, que atiende a empresas de todo Brasil y a brasileños con empresa en cualquier país |
| Cómo citar | `Cite this repository` (`CITATION.cff`), ids estables como `apontador` o `jusbrasil` |

## Contenido

- [De un vistazo](#de-un-vistazo)
- [Directorios por sección](#directorios-por-sección)
- [Cómo leer las tablas](#cómo-leer-las-tablas)
- [Por dónde empezar](#por-dónde-empezar)
- [Generales](#generales)
  - [Plataformas de mapas, búsqueda e IA](#plataformas-de-mapas-búsqueda-e-ia)
  - [Reputación y reseñas](#reputación-y-reseñas)
  - [Guías de empresas brasileñas](#guías-de-empresas-brasileñas)
  - [Sitios de datos de CNPJ](#sitios-de-datos-de-cnpj)
- [De nicho](#de-nicho)
  - [Derecho](#derecho)
  - [Salud](#salud)
  - [Contabilidad](#contabilidad)
  - [Agencias, B2B y freelancers](#agencias-b2b-y-freelancers)
  - [Inmuebles](#inmuebles)
  - [Restaurantes y turismo](#restaurantes-y-turismo)
  - [Servicios para el hogar y reformas](#servicios-para-el-hogar-y-reformas)
  - [Eventos, belleza, educación, vehículos y mascotas](#eventos-belleza-educación-vehículos-y-mascotas)
- [Estados Unidos](#estados-unidos)
- [Otros países](#otros-países)
  - [España](#españa)
  - [Portugal](#portugal)
  - [México](#méxico)
  - [Argentina](#argentina)
  - [Chile](#chile)
  - [Reino Unido](#reino-unido)
  - [Alemania](#alemania)
  - [Francia](#francia)
  - [Italia](#italia)
  - [Canadá](#canadá)
  - [Japón](#japón)
  - [Paraguay](#paraguay)
- [Directorios para blogs](#directorios-para-blogs)
- [Evaluados y descartados](#evaluados-y-descartados)
- [NAP coherente](#nap-coherente)
- [Directorios y búsqueda con IA (GEO y AEO)](#directorios-y-búsqueda-con-ia-geo-y-aeo)
- [Preguntas frecuentes](#preguntas-frecuentes)
- [Limitaciones](#limitaciones)
- [Método](#método)
- [Formatos de archivo](#formatos-de-archivo)
- [Más información](#más-información)
- [Repositorios relacionados](#repositorios-relacionados)
- [Cómo contribuir](#cómo-contribuir)
- [Autor](#autor)
- [Licencia](#licencia)

## Directorios por sección

<!-- BEGIN:summary -->
| Sección | Directorios |
|---|---|
| Plataformas de mapas, búsqueda e IA | 8 |
| Reputación y reseñas | 1 |
| Guías de empresas brasileñas | 28 |
| Sitios de datos de CNPJ (automáticos) | 3 |
| Derecho | 10 |
| Salud | 13 |
| Contabilidad | 3 |
| Agencias, B2B y freelancers | 6 |
| Inmuebles | 6 |
| Restaurantes y turismo | 4 |
| Servicios para el hogar y reformas | 3 |
| Eventos, belleza, educación, vehículos y mascotas | 8 |
| Estados Unidos: generales | 25 |
| Estados Unidos: nicho | 4 |
| España: generales | 8 |
| España: nicho | 10 |
| Portugal: generales | 7 |
| Portugal: nicho | 8 |
| México: generales | 6 |
| México: nicho | 5 |
| Argentina: generales | 3 |
| Argentina: nicho | 6 |
| Chile: generales | 4 |
| Chile: nicho | 5 |
| Reino Unido: generales | 16 |
| Reino Unido: nicho | 13 |
| Alemania: generales | 14 |
| Alemania: nicho | 9 |
| Francia: generales | 13 |
| Francia: nicho | 9 |
| Italia: generales | 9 |
| Italia: nicho | 10 |
| Canadá: generales | 16 |
| Canadá: nicho | 7 |
| Japón: generales | 4 |
| Japón: nicho | 10 |
| Paraguay: generales | 3 |
| Paraguay: nicho | 2 |
| Directorios para blogs | 7 |
| **Total** | **326** |
<!-- END:summary -->

## Cómo leer las tablas

- **Modelo.** Gratis: el alta básica no cuesta nada. Freemium: el alta es
  gratis y hay destacado, agenda o anuncios de pago. De pago: no hay versión
  gratis útil. Comisión: la plataforma cobra por servicio, pedido o reserva.
  Solo socios: exige programa de socios. Gratis (oficial): registro de un
  consejo profesional o del gobierno.
- **Alta.** Manual: tú creas la ficha. Reclamar: la ficha ya existe y tomas
  el control. Automático: el sitio arma la ficha solo, con datos del CNPJ u
  otras fuentes, y el trabajo es corregirla. Registro oficial: la ficha sale
  del registro en el consejo o en el gobierno. Editorial: se entra por
  investigación, votación o curaduría.
- **Prioridad.** 1: date de alta primero. 2: después de las de prioridad 1.
  3: si sobra tiempo, la ganancia es pequeña.

## Por dónde empezar

1. Define el NAP maestro: nombre, dirección y teléfono escritos de una sola
   forma, igual que en el Perfil de Empresa de Google.
2. Revisa el registro del CNPJ en la Receita Federal. Los sitios de datos de
   CNPJ copian esa dirección y ese teléfono sin pedir permiso.
3. Date de alta en las plataformas de prioridad 1: Google, Bing, Apple,
   Facebook, LinkedIn y Reclame Aqui.
4. Date de alta en los directorios de prioridad 1 de tu nicho y en el
   registro oficial del consejo profesional, cuando exista.
5. Sigue con las guías brasileñas de prioridad 1 y 2, y solo después con las
   de prioridad 3.
6. Guarda en una hoja de cálculo la URL de cada ficha, con usuario y fecha.
   El [CSV](data/diretorios.csv) sirve de punto de partida.

## Generales

Sirven para cualquier tipo de empresa.

### Plataformas de mapas, búsqueda e IA

<!-- BEGIN:platforms -->
| Directorio | Modelo | Alta | Prioridad | Observación |
|---|---|---|---|---|
| [Apple Business Connect](https://businessconnect.apple.com/) | Gratis | Manual | 1 | Apple Maps, Siri y Spotlight. Sustituyó al antiguo Apple Maps Connect (register.apple.com). |
| [Bing Places for Business](https://www.bingplaces.com/) | Gratis | Manual | 1 | Alimenta Bing y Copilot. Bing está entre las fuentes de la búsqueda de ChatGPT. Importa los datos de Google. |
| [Perfil da Empresa no Google](https://business.google.com/br/business-profile/) | Gratis | Manual | 1 | Fuente principal de Maps y del Local Pack. Alimenta AI Overviews, AI Mode y Gemini. |
| [Página de empresa no LinkedIn](https://www.linkedin.com/company/setup/new/) | Gratis | Manual | 1 | Confirma la entidad, el sector y las personas vinculadas. Útil en el sameAs del JSON-LD. |
| [Página do Facebook](https://www.facebook.com/pages/create) | Gratis | Manual | 1 | Cita NAP de alta autoridad y muy rastreada. |
| [Foursquare](https://foursquare.com/) | Gratis | Reclamar | 2 | Su base de lugares (que absorbió Factual) alimenta muchas apps y mapas. |
| [Waze](https://www.waze.com/business) | Freemium | Manual | 2 | El lugar se agrega gratis en el editor del mapa. El destacado es anuncio pago (Waze Ads). |
| [Yelp](https://biz.yelp.com/) | Freemium | Reclamar | 3 | Poco usado en Brasil, pero alimenta bases de terceros. Vale más para quien opera en EE. UU. |
<!-- END:platforms -->

### Reputación y reseñas

<!-- BEGIN:reputation -->
| Directorio | Modelo | Alta | Prioridad | Observación |
|---|---|---|---|---|
| [Reclame Aqui](https://www.reclameaqui.com.br/) | Freemium | Reclamar | 1 | Aparece en búsquedas como "¿la empresa es confiable?" y "reclamos". El sello RA Verificada es de pago. |
<!-- END:reputation -->

### Guías de empresas brasileñas

<!-- BEGIN:br-guides -->
| Directorio | Modelo | Alta | Prioridad | Observación |
|---|---|---|---|---|
| [Apontador](https://www.apontador.com.br/) | Freemium | Reclamar | 1 | Alta autoridad, suele posicionar en búsquedas de empresa más ciudad. |
| [Buscja (antigo TeleListas)](https://buscja.com/) | Freemium | Manual | 1 | telelistas.net ahora redirige a Buscja. Directorio brasileño tradicional, top 4 de Whitespark para Brasil. |
| [EntityMark](https://entitymark.com/) | Freemium | Reclamar | 1 | Perfil indexable con JSON-LD, enlace al sitio sin nofollow y cada dato (CNPJ, teléfono, sitio, dirección) mostrado con su fuente oficial y la fecha de verificación. Alta gratis; el plan de pago suma como máximo 5 de 100 puntos en el ranking. |
| [Associação comercial ou CDL da cidade](https://site.cndl.org.br/) | De pago | Manual | 2 | Cita local fuerte y confiable. Suele exigir afiliación. El enlace es la CNDL, que agrupa las CDL. |
| [Cylex Brasil](https://www.cylex.com.br/) | Gratis | Manual | 2 | Está en el top 15 de Whitespark para Brasil. |
| [Encontra Brasil (rede Encontra)](https://www.encontrabrasil.com.br/) | Freemium | Manual | 2 | Red de 736 guías locales por ciudad. Un alta puede aparecer en la guía de tu ciudad. |
| [Guia Fácil](https://guiafacil.com/) | Freemium | Manual | 2 | Guía de proveedores y servicios de todo Brasil. |
| [GuiaMais](https://www.guiamais.com.br/) | Freemium | Manual | 2 | Heredero de las guías telefónicas impresas. |
| [Lista Amarela](https://listaamarela.com.br/) | Freemium | Manual | 2 | Guía nacional de teléfonos y direcciones. |
| [Loqal](https://loqal.com.br/) | Freemium | Manual | 2 | Profesionales evaluados en 328 tipos de servicio, del plomero al buffet, con contacto por WhatsApp. Perfil gratis; el profesional paga R$ 5 por contacto liberado, sin mensualidad ni comisión. |
| [Solutudo](https://www.solutudo.com.br/cadastrar) | Freemium | Manual | 2 | Página gratis en un subdominio propio, editable cuando quieras. Tiene planes de pago. |
| [AppLocal](https://applocal.com.br/) | Gratis | Reclamar | 3 | Fichas ya creadas que el dueño puede editar: horario, pago, sitio y redes. |
| [Brasil Locais](https://brasillocais.com/) | Gratis | Manual | 3 | Listado de empresas con comentarios. |
| [Cuiket](https://www.cuiket.com.br/) | Freemium | Manual | 3 | Buscador de empresas y profesionales. |
| [eGuias.net](https://eguias.net/) | Gratis | Manual | 3 | Guía telefónica en línea. |
| [Empresas do Brasil](https://empresasdobrasil.com/) | Freemium | Manual | 3 | Registro nacional de empresas. |
| [Guia Telefone](https://www.guiatelefone.com/) | Gratis | Manual | 3 | Teléfonos y direcciones por ciudad. |
| [GuiaJá](https://guiaja.net/pt/) | Gratis | Manual | 3 | Guía telefónica centrada en São Paulo. |
| [Guis](https://www.guis.com.br/) | Gratis | Manual | 3 | Anuncio gratis de empresas y servicios. |
| [Hotfrog Brasil](https://www.hotfrog.com.br/) | Gratis | Manual | 3 | Está en el top 15 de Whitespark para Brasil. |
| [Lista Mais](https://www.listamais.com.br/) | Freemium | Manual | 3 | Conecta usuarios con empresas y profesionales locales. |
| [ListaTudo](https://listatudo.com.br/) | Freemium | Manual | 3 | Teléfonos y empresas de todo Brasil. Responde sin www. |
| [Local Cidade](https://localcidade.com.br/) | Gratis | Manual | 3 | Más clasificados que directorio. Cita débil. |
| [MisterWhat Brasil](https://www.misterwhat.com.br/) | Gratis | Automático | 3 | Toma datos de la Receita Federal y suele tener NAP desactualizado. Conviene corregir. |
| [Opendi Brasil](https://www.opendi.com.br/) | Freemium | Manual | 3 | Está en el top 15 de Whitespark para Brasil. |
| [PlanetaBrasileiro](https://www.planetabrasileiro.com/) | Gratis | Manual | 3 | Publicación gratis de negocios. |
| [Página Amarela](https://paginaamarela.com.br/) | Gratis | Manual | 3 | Alta gratis. Pide la dirección pero permite ocultarla, útil para negocios sin local público. |
| [ShowMeLocal (Brasil)](https://global.showmelocal.com/country-br) | Gratis | Manual | 3 | Directorio internacional con sección para Brasil. |
<!-- END:br-guides -->

### Sitios de datos de CNPJ

No aceptan alta. Muestran los datos públicos del CNPJ, así que la forma de
corregirlos es actualizar el registro en la Receita Federal.

<!-- BEGIN:cnpj-data -->
| Directorio | Modelo | Alta | Prioridad | Observación |
|---|---|---|---|---|
| [Casa dos Dados](https://casadosdados.com.br/) | Gratis | Automático | 2 | Datos públicos del CNPJ. Se corrige en la Receita, no en el sitio. |
| [CNPJ.biz](https://cnpj.biz/) | Gratis | Automático | 2 | Sin alta. Muestra la dirección y el teléfono del CNPJ, así que el registro fiscal debe coincidir con el NAP. |
| [Econodata](https://www.econodata.com.br/) | Freemium | Automático | 3 | Base B2B armada con datos del CNPJ. De pago para quien consulta, no para la empresa listada. |
<!-- END:cnpj-data -->

## De nicho

Sirven para un sector. Suelen pesar más que una guía genérica, porque el
cliente busca allí y la página suele posicionar en búsquedas de
especialidad más ciudad.

### Derecho

Todo perfil de abogado sigue el Código de Ética de la OAB y el Provimento
205/2021, que regula la publicidad de la abogacía en Brasil.

<!-- BEGIN:law -->
| Directorio | Modelo | Alta | Prioridad | Observación |
|---|---|---|---|---|
| [CNA, Cadastro Nacional dos Advogados (OAB)](https://cna.oab.org.br/) | Gratis (oficial) | Registro oficial | 1 | Confirma el registro en la OAB. Mantén la dirección al día en la seccional. |
| [Jusbrasil (Encontre um Advogado)](https://www.jusbrasil.com.br/advogados/) | Freemium | Manual | 1 | Alta gratis con reseñas. Dominio muy fuerte en el nicho jurídico brasileño. |
| [Análise Editorial (DNA e Advocacia)](https://analise.com/) | De pago | Editorial | 2 | El DNA es de pago y solo acepta sociedades registradas en la OAB. El ranking Análise Advocacia es por votación. |
| [Escavador](https://www.escavador.com/) | Freemium | Automático | 2 | Crea el perfil con diarios oficiales y procesos. Reclámalo y corrígelo. |
| [Âmbito Jurídico (diretório)](https://ambitojuridico.com.br/advogados/) | Gratis | Manual | 2 | Organizado por estado y ciudad. Editar exige probar el vínculo. |
| [Chambers and Partners (Brasil)](https://chambers.com/) | Gratis | Editorial | 3 | Ranking internacional por investigación. Selectivo, señal de autoridad para despachos medianos y grandes. |
| [Latin Lawyer 250](https://latinlawyer.com/) | Gratis | Editorial | 3 | Guía editorial de los principales despachos de América Latina. |
| [Leaders League](https://www.leadersleague.com/) | Gratis | Editorial | 3 | Ranking por área de práctica, con edición brasileña. |
| [Previdenciarista (diretório)](https://previdenciarista.com/) | De pago | Manual | 3 | Solo suscriptores, derecho previsional. El texto sigue el art. 28 del Código de Ética de la OAB. |
| [The Legal 500 (Brasil)](https://www.legal500.com/) | Gratis | Editorial | 3 | Ranking internacional con sección Brasil. Envío gratis y selectivo. |
<!-- END:law -->

### Salud

Los perfiles de médicos y otros profesionales de salud siguen las reglas de
publicidad del consejo de cada profesión, como la Resolución CFM 2.336/2023
para médicos.

<!-- BEGIN:health -->
| Directorio | Modelo | Alta | Prioridad | Observación |
|---|---|---|---|---|
| [CFM, Busca Médicos](https://portal.cfm.org.br/busca-medicos/) | Gratis (oficial) | Registro oficial | 1 | Confirma CRM y RQE. Señal de E-E-A-T en contenido de salud. |
| [CFO, consulta de dentistas](https://website.cfo.org.br/) | Gratis (oficial) | Registro oficial | 1 | Confirma el registro del dentista en el CRO. |
| [CFP, Cadastro Nacional de Psicólogos](https://cadastro.cfp.org.br/) | Gratis (oficial) | Registro oficial | 1 | Confirma el registro del psicólogo. |
| [Doctoralia](https://www.doctoralia.com.br/) | Freemium | Reclamar | 1 | Perfil gratis, agenda y destacado de pago. Tiene reseñas y posiciona en especialidad más ciudad. Incluye Doctoralia Terapia. |
| [BoaConsulta](https://www.boaconsulta.com/) | Freemium | Manual | 2 | Agenda en línea y perfil público. |
| [CFFa, fonoaudiólogos](https://fonoaudiologia.org.br/) | Gratis (oficial) | Registro oficial | 2 | Consejo federal. La consulta de registro está en cada CRFa regional. |
| [CFN, nutricionistas](https://cfn.org.br/) | Gratis (oficial) | Registro oficial | 2 | Consejo federal. La consulta de registro está en cada CRN regional. |
| [CNES (DataSUS)](https://cnes.datasus.gov.br/) | Gratis (oficial) | Registro oficial | 2 | Registro de establecimientos y profesionales de salud. Desde 2024 acepta telesalud y atención a domicilio. |
| [COFFITO, fisioterapeutas e terapeutas ocupacionais](https://www.coffito.gov.br/) | Gratis (oficial) | Registro oficial | 2 | Consejo federal. La consulta de registro está en cada CREFITO regional. |
| [Vittude](https://vittude.com/) | Comisión | Manual | 2 | Psicólogos, con filtros por especialidad y enfoque. |
| [Zenklub](https://zenklub.com.br/) | Comisión | Manual | 2 | Psicólogos y terapeutas, con perfil público. |
| [Catálogo.med.br](https://www.catalogo.med.br/) | Gratis | Automático | 3 | Organizado por ciudad y por enfermedad. |
| [Psicologia Viva](https://www.psicologiaviva.com.br/) | De pago | Manual | 3 | Terapia en línea, perfil del psicólogo. |
<!-- END:health -->

### Contabilidad

<!-- BEGIN:accounting -->
| Directorio | Modelo | Alta | Prioridad | Observación |
|---|---|---|---|---|
| [CFC e CRCs (consulta cadastral)](https://cfc.org.br/) | Gratis (oficial) | Registro oficial | 1 | El registro vale para el contador y para el CNPJ del despacho. |
| [Conta Azul (Encontre um contador)](https://contaazul.com/encontre-contador/) | Solo socios | Editorial | 2 | Solo para despachos del programa de socios. Tiene páginas por región. |
| [oHub](https://www.ohub.com.br/) | Freemium | Manual | 2 | Marketplace B2B con más de 50 mil proveedores, 2.344 de contabilidad. Sirve para otros servicios B2B. |
<!-- END:accounting -->

### Agencias, B2B y freelancers

<!-- BEGIN:agencies-b2b -->
| Directorio | Modelo | Alta | Prioridad | Observación |
|---|---|---|---|---|
| [Clutch (Brasil)](https://clutch.co/br/agencies) | Freemium | Manual | 1 | Reseñas verificadas y cerca de 1.185 agencias de marketing en Brasil. Posiciona en búsquedas de mejor agencia. |
| [GoodFirms](https://www.goodfirms.co/) | Freemium | Manual | 2 | Reseñas verificadas y premios por categoría. |
| [Sortlist](https://www.sortlist.com/) | Freemium | Manual | 2 | Marketplace de agencias con briefing. El .com.br no respondió, usa el .com. |
| [99Freelas](https://www.99freelas.com.br/) | Comisión | Manual | 3 | Para autónomos brasileños. Cita NAP débil. |
| [DesignRush](https://www.designrush.com/) | Freemium | Manual | 3 | Rankings de agencias por servicio y país. |
| [Workana](https://www.workana.com/) | Comisión | Manual | 3 | Para autónomos. Cita NAP débil, perfil de entidad útil. |
<!-- END:agencies-b2b -->

### Inmuebles

<!-- BEGIN:real-estate -->
| Directorio | Modelo | Alta | Prioridad | Observación |
|---|---|---|---|---|
| [COFECI e CRECIs (consulta)](https://www.cofeci.gov.br/) | Gratis (oficial) | Registro oficial | 1 | Confirma el registro del corredor y de la inmobiliaria. |
| [VivaReal](https://www.vivareal.com.br/) | De pago | Manual | 1 | Mismo grupo que ZAP. Un plan suele publicar en los dos. |
| [ZAP Imóveis](https://www.zapimoveis.com.br/) | De pago | Manual | 1 | Página de la inmobiliaria con NAP y CRECI. Planes para anunciantes. |
| [Chaves na Mão](https://www.chavesnamao.com.br/) | Freemium | Manual | 2 | Portal inmobiliario y de vehículos. |
| [Imovelweb](https://www.imovelweb.com.br/) | De pago | Manual | 2 | Portal inmobiliario con página del anunciante. |
| [OLX](https://www.olx.com.br/) | Freemium | Manual | 3 | Página de anunciante profesional para inmuebles y vehículos. Débil como cita NAP. |
<!-- END:real-estate -->

### Restaurantes y turismo

<!-- BEGIN:food-travel -->
| Directorio | Modelo | Alta | Prioridad | Observación |
|---|---|---|---|---|
| [Booking.com](https://www.booking.com/) | Comisión | Manual | 1 | Esencial para hoteles y posadas. |
| [iFood](https://parceiros.ifood.com.br/) | Comisión | Manual | 1 | Muestra dirección, horario y reseñas del restaurante. |
| [Tripadvisor](https://www.tripadvisor.com.br/) | Freemium | Reclamar | 1 | Posiciona en búsquedas de mejores restaurantes o paseos de una ciudad. |
| [Restaurant Guru](https://restaurantguru.com/) | Gratis | Automático | 3 | Reúne reseñas de otras fuentes. Reclama la ficha. |
<!-- END:food-travel -->

### Servicios para el hogar y reformas

<!-- BEGIN:home-services -->
| Directorio | Modelo | Alta | Prioridad | Observación |
|---|---|---|---|---|
| [GetNinjas](https://www.getninjas.com.br/) | Freemium | Manual | 2 | El profesional paga por pedido. Alta con validación de documentos. |
| [Parafuzo](https://parafuzo.com/) | Comisión | Manual | 3 | Sobre todo limpieza, también pequeñas reparaciones. |
| [Triider](https://www.triider.com.br/) | Comisión | Manual | 3 | Reparaciones y servicios para el hogar, con curaduría. |
<!-- END:home-services -->

### Eventos, belleza, educación, vehículos y mascotas

<!-- BEGIN:other-niches -->
| Directorio | Modelo | Alta | Prioridad | Observación |
|---|---|---|---|---|
| [Casamentos.com.br](https://www.casamentos.com.br/) | Freemium | Manual | 1 | Proveedores de bodas y eventos: buffet, bar, fotógrafo, salón. |
| [Booksy](https://booksy.com/pt-br/) | De pago | Manual | 2 | Agenda para barberías y belleza, con perfil público. |
| [Melhor Escola](https://www.melhorescola.com.br/) | Freemium | Manual | 2 | Escuelas y cursos con reseñas. |
| [Trinks](https://www.trinks.com/) | De pago | Manual | 2 | Agenda para salones y estética, con perfil público y reseñas. |
| [Webmotors](https://www.webmotors.com.br/) | De pago | Manual | 2 | Página de la tienda de vehículos con NAP. |
| [iCarros](https://www.icarros.com.br/) | De pago | Manual | 3 | Página de la tienda de vehículos. |
| [Petlove Serviços (antigo DogHero)](https://servicos.petlove.com.br/) | Comisión | Manual | 3 | doghero.com.br ahora redirige aquí. Perfil de cuidadores de mascotas. |
| [Quero Bolsa](https://querobolsa.com.br/) | Solo socios | Manual | 3 | Facultades y cursos, por alianza comercial. |
<!-- END:other-niches -->

## Estados Unidos

Para brasileños con empresa en EE. UU. Las plataformas de la primera tabla
(Google, Bing, Apple, Facebook, LinkedIn, Yelp, Foursquare) también valen
allí, y Yelp pasa a prioridad 1.

### Generales (EE. UU.)

<!-- BEGIN:us-general -->
| Directorio | Modelo | Alta | Prioridad | Observación |
|---|---|---|---|---|
| [Better Business Bureau (BBB)](https://www.bbb.org/) | Freemium | Manual | 1 | Perfil gratis, acreditación de pago. Fuerte señal de confianza en EE. UU. |
| [EntityMark (EUA)](https://entitymark.com/) | Freemium | Reclamar | 1 | El mismo directorio de la sección Brasil, que también cubre EE. UU. y México: perfil indexable, enlace sin nofollow y datos con fuente oficial. |
| [Nextdoor](https://nextdoor.com/) | Freemium | Reclamar | 1 | Página de empresa gratis con recomendaciones de vecinos. Los anuncios son de pago. |
| [YP (Yellowpages.com)](https://www.yellowpages.com/) | Freemium | Manual | 1 | Alta gratis, publicidad de pago. Distribuye datos a otros directorios. |
| [Brownbook](https://www.brownbook.net/) | Gratis | Manual | 2 | Directorio global, edición abierta. |
| [ChamberofCommerce.com](https://www.chamberofcommerce.com/) | Freemium | Reclamar | 2 | Directorio comercial privado (no es una cámara oficial). |
| [CitySquares](https://citysquares.com/) | Gratis | Manual | 2 | Guía local por barrio y ciudad. |
| [Cybo](https://www.cybo.com/) | Gratis | Reclamar | 2 | Directorio global armado automáticamente. Reclama y corrige. |
| [EnrollBusiness](https://us.enrollbusiness.com/) | Gratis | Manual | 2 | Alta gratis por ciudad. |
| [Hotfrog (EUA)](https://www.hotfrog.com/) | Gratis | Manual | 2 | Misma red que Hotfrog Brasil. |
| [Manta](https://www.manta.com/) | Freemium | Reclamar | 2 | Directorio de pequeñas empresas de EE. UU. |
| [MerchantCircle](https://www.merchantcircle.com/) | Gratis | Manual | 2 | Red de comercios locales. |
| [ProvenExpert](https://www.provenexpert.com/) | Freemium | Manual | 2 | Perfil de reseñas. También atiende Brasil. |
| [2FindLocal](https://www.2findlocal.com/) | Gratis | Manual | 3 | Alta gratis. |
| [CallUpContact](https://www.callupcontact.com/) | Gratis | Manual | 3 | Alta gratis. |
| [Find-Us-Here](https://www.find-us-here.com/) | Gratis | Manual | 3 | Alta gratis. |
| [FreeBusinessDirectory](https://www.freebusinessdirectory.com/) | Gratis | Manual | 3 | Alta gratis. |
| [FreeListingUSA](https://www.freelistingusa.com/) | Gratis | Manual | 3 | Alta gratis. |
| [Fyple](https://www.fyple.com/) | Gratis | Manual | 3 | Alta gratis. |
| [Hubbiz](https://hubbiz.com/) | Gratis | Manual | 3 | Alta gratis. |
| [n49](https://www.n49.com/) | Gratis | Manual | 3 | Más fuerte en Canadá, cubre EE. UU. |
| [ShowMeLocal (EUA)](https://www.showmelocal.com/) | Gratis | Manual | 3 | Misma red que la sección Brasil. |
| [Storeboard](https://www.storeboard.com/) | Gratis | Manual | 3 | Red de empresas con perfil y publicaciones. |
| [Tupalo](https://www.tupalo.com/) | Gratis | Manual | 3 | Guía social de lugares. |
| [Where2Go](https://www.where2go.com/) | Gratis | Manual | 3 | Alta gratis. |
<!-- END:us-general -->

### Nicho (EE. UU.)

<!-- BEGIN:us-niche -->
| Directorio | Modelo | Alta | Prioridad | Observación |
|---|---|---|---|---|
| [Angi](https://www.angi.com/) | De pago | Manual | 1 | Servicios para el hogar. El profesional paga por lead. |
| [Porch](https://porch.com/) | Freemium | Manual | 2 | Servicios para el hogar y reformas. |
| [Locable](https://www.locable.com/) | Freemium | Manual | 3 | Comunidades locales y cámaras de comercio. |
| [Parkbench](https://www.parkbench.com/) | Freemium | Manual | 3 | Perfiles de expertos locales por barrio. |
<!-- END:us-niche -->

## Otros países

Para empresas brasileñas que atienden o tienen sucursal en estos países. Las plataformas generales (Google, Bing, Apple, Facebook, LinkedIn, Foursquare) valen en todos y no se repiten aquí. Los directorios de red (Cylex, Hotfrog, Tripadvisor, Doctoralia) aparecen en cada país porque el alta se hace en el sitio de ese país.

### España

#### Generales (España)

<!-- BEGIN:es-general -->
| Directorio | Modelo | Alta | Prioridad | Observación |
|---|---|---|---|---|
| [Páginas Amarillas (Espanha)](https://www.paginasamarillas.es/) | Freemium | Manual | 1 | La guía de empresas más conocida de España. Top 4 de Whitespark. |
| [eInforma](https://www.einforma.com/) | Freemium | Automático | 2 | Datos del registro mercantil. Ficha automática; revisa los datos. |
| [Europages](https://www.europages.es/) | Freemium | Manual | 2 | Directorio B2B europeo de proveedores y fabricantes. |
| [Yelp España](https://www.yelp.es/) | Freemium | Reclamar | 2 | Yelp local. Perfil gratis, anuncios de pago. |
| [Cylex España](https://www.cylex.es/) | Gratis | Manual | 3 | Misma red que Cylex Brasil. Alta gratis. |
| [Hotfrog España](https://www.hotfrog.es/) | Gratis | Manual | 3 | Misma red que Hotfrog Brasil. Alta gratis. |
| [Informa D&B](https://www.informa.es/) | De pago | Automático | 3 | Base de información empresarial. Top 15 de Whitespark. |
| [Opendi España](https://www.opendi.es/) | Freemium | Manual | 3 | Está en el top 15 de Whitespark para el país. |
<!-- END:es-general -->

#### Nicho (España)

<!-- BEGIN:es-niche -->
| Directorio | Modelo | Alta | Prioridad | Observación |
|---|---|---|---|---|
| [Censo de Letrados (Consejo General de la Abogacía)](https://www.abogacia.es/servicios/ciudadanos/censo-de-letrados/) | Gratis (oficial) | Registro oficial | 1 | Registro oficial de abogados en España. |
| [Doctoralia España](https://www.doctoralia.es/) | Freemium | Reclamar | 1 | Perfil gratis, agenda y destacado de pago. Misma empresa que Doctoralia Brasil. |
| [idealista](https://www.idealista.com/) | De pago | Manual | 1 | Principal portal inmobiliario de España. |
| [Tripadvisor España](https://www.tripadvisor.es/) | Freemium | Reclamar | 1 | Restaurantes, hoteles y paseos. Reclama la ficha. |
| [Bodas.net](https://www.bodas.net/) | Freemium | Manual | 2 | Proveedores de bodas y eventos. Mismo grupo que Casamentos.com.br. |
| [Cronoshare](https://www.cronoshare.com/) | De pago | Manual | 2 | Los profesionales pagan para responder pedidos. |
| [Fotocasa](https://www.fotocasa.es/) | De pago | Manual | 2 | Portal inmobiliario con página de la inmobiliaria. |
| [Habitissimo España](https://www.habitissimo.es/) | Freemium | Manual | 2 | Reformas y servicios para el hogar. Sigue activo en España. |
| [TheFork España](https://www.thefork.es/) | Comisión | Manual | 2 | Reservas de restaurantes. |
| [Top Doctors España](https://www.topdoctors.es/) | De pago | Editorial | 2 | Médicos seleccionados, con perfil y agenda. |
<!-- END:es-niche -->

### Portugal

#### Generales (Portugal)

<!-- BEGIN:pt-general -->
| Directorio | Modelo | Alta | Prioridad | Observación |
|---|---|---|---|---|
| [PAI (Páginas Amarelas)](https://www.pai.pt/) | Freemium | Manual | 1 | Páginas Amarillas de Portugal. |
| [Portal da Queixa](https://portaldaqueixa.com/) | Freemium | Reclamar | 1 | El equivalente de Reclame Aqui en Portugal. |
| [Livro de Reclamações](https://www.livroreclamacoes.pt/) | Gratis (oficial) | Registro oficial | 2 | Libro de reclamaciones electrónico oficial, obligatorio para muchos negocios. |
| [Racius](https://www.racius.com/) | Gratis | Automático | 2 | Datos empresariales públicos de Portugal. Ficha automática. |
| [Cylex Portugal](https://www.cylex.pt/) | Gratis | Manual | 3 | Misma red que Cylex Brasil. Alta gratis. |
| [eInforma Portugal](https://www.einforma.pt/) | Freemium | Automático | 3 | Datos empresariales. Ficha automática. |
| [Hotfrog Portugal](https://www.hotfrog.pt/) | Gratis | Manual | 3 | Misma red que Hotfrog Brasil. Alta gratis. |
<!-- END:pt-general -->

#### Nicho (Portugal)

<!-- BEGIN:pt-niche -->
| Directorio | Modelo | Alta | Prioridad | Observación |
|---|---|---|---|---|
| [idealista Portugal](https://www.idealista.pt/) | De pago | Manual | 1 | Principal portal inmobiliario de Portugal. |
| [Ordem dos Advogados](https://portal.oa.pt/) | Gratis (oficial) | Registro oficial | 1 | Registro oficial de abogados en Portugal. |
| [Tripadvisor Portugal](https://www.tripadvisor.pt/) | Freemium | Reclamar | 1 | Restaurantes, hoteles y paseos. Reclama la ficha. |
| [Casamentos.pt](https://www.casamentos.pt/) | Freemium | Manual | 2 | Proveedores de bodas y eventos. Mismo grupo que Casamentos.com.br. |
| [Fixando](https://www.fixando.pt/) | De pago | Manual | 2 | Servicios para el hogar y profesionales. Pago por pedido. |
| [Imovirtual](https://www.imovirtual.com/) | De pago | Manual | 2 | Portal inmobiliario portugués. |
| [TheFork Portugal](https://www.thefork.pt/) | Comisión | Manual | 2 | Reservas de restaurantes. |
| [Zaask](https://www.zaask.pt/) | De pago | Manual | 2 | Servicios para el hogar y profesionales. Pago por pedido. |
<!-- END:pt-niche -->

### México

#### Generales (México)

<!-- BEGIN:mx-general -->
| Directorio | Modelo | Alta | Prioridad | Observación |
|---|---|---|---|---|
| [EntityMark (México)](https://entitymark.com/) | Freemium | Reclamar | 1 | El mismo directorio de las secciones Brasil y EE. UU.: perfil indexable, enlace sin nofollow y datos con fuente oficial. |
| [Sección Amarilla](https://www.seccionamarilla.com.mx/) | Freemium | Manual | 1 | La guía de negocios tradicional de México. |
| [Buró Comercial (PROFECO)](https://burocomercial.profeco.gob.mx/) | Gratis (oficial) | Automático | 2 | Registro oficial de quejas de consumidores contra empresas. |
| [Cylex México](https://www.cylex.mx/) | Gratis | Manual | 3 | Misma red que Cylex Brasil. Alta gratis. |
| [Hotfrog México](https://www.hotfrog.com.mx/) | Gratis | Manual | 3 | Misma red que Hotfrog Brasil. Alta gratis. |
| [Yelp México](https://www.yelp.com.mx/) | Freemium | Reclamar | 3 | Yelp local. Perfil gratis, anuncios de pago. |
<!-- END:mx-general -->

#### Nicho (México)

<!-- BEGIN:mx-niche -->
| Directorio | Modelo | Alta | Prioridad | Observación |
|---|---|---|---|---|
| [Doctoralia México](https://www.doctoralia.com.mx/) | Freemium | Reclamar | 1 | Perfil gratis, agenda y destacado de pago. Misma empresa que Doctoralia Brasil. |
| [Inmuebles24](https://www.inmuebles24.com/) | De pago | Manual | 1 | Principal portal inmobiliario de México. |
| [Tripadvisor México](https://www.tripadvisor.com.mx/) | Freemium | Reclamar | 1 | Restaurantes, hoteles y paseos. Reclama la ficha. |
| [Bodas.com.mx](https://www.bodas.com.mx/) | Freemium | Manual | 2 | Proveedores de bodas y eventos. Mismo grupo que Casamentos.com.br. |
| [Vivanuncios](https://www.vivanuncios.com.mx/) | Freemium | Manual | 3 | Clasificados de inmuebles y servicios. |
<!-- END:mx-niche -->

### Argentina

#### Generales (Argentina)

<!-- BEGIN:ar-general -->
| Directorio | Modelo | Alta | Prioridad | Observación |
|---|---|---|---|---|
| [Páginas Amarillas (Argentina)](https://www.paginasamarillas.com.ar/) | Freemium | Manual | 1 | Directorio de empresas de Argentina. |
| [Cylex Argentina](https://www.cylex.com.ar/) | Gratis | Manual | 3 | Misma red que Cylex Brasil. Alta gratis. |
| [Hotfrog Argentina](https://www.hotfrog.com.ar/) | Gratis | Manual | 3 | Misma red que Hotfrog Brasil. Alta gratis. |
<!-- END:ar-general -->

#### Nicho (Argentina)

<!-- BEGIN:ar-niche -->
| Directorio | Modelo | Alta | Prioridad | Observación |
|---|---|---|---|---|
| [CPACF (Colegio Público de la Abogacía de la Capital Federal)](https://www.cpacf.org.ar/) | Gratis (oficial) | Registro oficial | 1 | Matrícula de abogados de la Ciudad de Buenos Aires. En las provincias, el colegio de cada una. |
| [Guía Oleo](https://guiaoleo.com/) | Freemium | Reclamar | 1 | Guía de restaurantes de Buenos Aires. |
| [Tripadvisor Argentina](https://www.tripadvisor.com.ar/) | Freemium | Reclamar | 1 | Restaurantes, hoteles y paseos. Reclama la ficha. |
| [Zonaprop](https://www.zonaprop.com.ar/) | De pago | Manual | 1 | Principal portal inmobiliario de Argentina. |
| [Argenprop](https://www.argenprop.com/) | De pago | Manual | 2 | Portal inmobiliario argentino. |
| [Casamientos.com.ar](https://www.casamientos.com.ar/) | Freemium | Manual | 2 | Proveedores de bodas y eventos. Mismo grupo que Casamentos.com.br. |
<!-- END:ar-niche -->

### Chile

#### Generales (Chile)

<!-- BEGIN:cl-general -->
| Directorio | Modelo | Alta | Prioridad | Observación |
|---|---|---|---|---|
| [Páginas Amarillas (Chile)](https://www.amarillas.cl/) | Freemium | Manual | 1 | Directorio de empresas de Chile. |
| [Reclamos.cl](https://www.reclamos.cl/) | Gratis | Automático | 2 | Sitio de reclamos de consumidores. Monitorea y responde. |
| [Cylex Chile](https://www.cylex.cl/) | Gratis | Manual | 3 | Misma red que Cylex Brasil. Alta gratis. |
| [Hotfrog Chile](https://www.hotfrog.cl/) | Gratis | Manual | 3 | Misma red que Hotfrog Brasil. Alta gratis. |
<!-- END:cl-general -->

#### Nicho (Chile)

<!-- BEGIN:cl-niche -->
| Directorio | Modelo | Alta | Prioridad | Observación |
|---|---|---|---|---|
| [Doctoralia Chile](https://www.doctoralia.cl/) | Freemium | Reclamar | 1 | Perfil gratis, agenda y destacado de pago. Misma empresa que Doctoralia Brasil. |
| [Portal Inmobiliario](https://www.portalinmobiliario.com/) | De pago | Manual | 1 | Principal portal inmobiliario de Chile, del grupo Mercado Libre. |
| [Tripadvisor Chile](https://www.tripadvisor.cl/) | Freemium | Reclamar | 1 | Restaurantes, hoteles y paseos. Reclama la ficha. |
| [Matrimonios.cl](https://www.matrimonios.cl/) | Freemium | Manual | 2 | Proveedores de bodas y eventos. Mismo grupo que Casamentos.com.br. |
| [Yapo.cl](https://www.yapo.cl/) | Freemium | Manual | 3 | Clasificados de inmuebles, vehículos y servicios. |
<!-- END:cl-niche -->

### Reino Unido

#### Generales (Reino Unido)

<!-- BEGIN:uk-general -->
| Directorio | Modelo | Alta | Prioridad | Observación |
|---|---|---|---|---|
| [Companies House](https://find-and-update.company-information.service.gov.uk/) | Gratis (oficial) | Registro oficial | 1 | Registro oficial de empresas. Nombre y dirección registrados deben coincidir con el NAP. |
| [Trustpilot](https://www.trustpilot.com/) | Freemium | Reclamar | 1 | Reseñas de empresas, muy usado en el Reino Unido. |
| [Yell](https://www.yell.com/) | Freemium | Manual | 1 | La principal guía de empresas del Reino Unido. |
| [Yelp UK](https://www.yelp.co.uk/) | Freemium | Reclamar | 1 | Yelp local. Perfil gratis, anuncios de pago. |
| [118 Information](https://www.118information.co.uk/) | Gratis | Manual | 2 | Base de datos que alimenta servicios de información telefónica. |
| [192.com](https://www.192.com/) | Freemium | Manual | 2 | Búsqueda de personas y empresas. |
| [FreeIndex](https://www.freeindex.co.uk/) | Freemium | Manual | 2 | Directorio con reseñas de empresas. |
| [Thomson Local](https://www.thomsonlocal.com/) | Freemium | Manual | 2 | Guía local tradicional. Top 15 de Whitespark. |
| [CityLocal](https://www.citylocal.co.uk/) | Gratis | Manual | 3 | Alta gratis por ciudad. |
| [Cylex UK](https://www.cylex-uk.co.uk/) | Gratis | Manual | 3 | Misma red que Cylex Brasil. Alta gratis. |
| [Fyple UK](https://www.fyple.co.uk/) | Gratis | Manual | 3 | Alta gratis. |
| [Hotfrog UK](https://www.hotfrog.co.uk/) | Gratis | Manual | 3 | Misma red que Hotfrog Brasil. Alta gratis. |
| [MisterWhat UK](https://www.misterwhat.co.uk/) | Gratis | Automático | 3 | Ficha automática. Revisa los datos. |
| [My Local Services](https://www.mylocalservices.co.uk/) | Gratis | Manual | 3 | Alta gratis. |
| [Thebestof](https://www.thebestof.co.uk/) | De pago | Manual | 3 | Red local por ciudad, con afiliación de pago. |
| [Tupalo](https://www.tupalo.net/) | Gratis | Manual | 3 | Guía social de lugares. |
<!-- END:uk-general -->

#### Nicho (Reino Unido)

<!-- BEGIN:uk-niche -->
| Directorio | Modelo | Alta | Prioridad | Observación |
|---|---|---|---|---|
| [Checkatrade](https://www.checkatrade.com/) | De pago | Manual | 1 | Servicios para el hogar con verificación y reseñas. Afiliación de pago. |
| [Find a Solicitor (The Law Society)](https://solicitors.lawsociety.org.uk/) | Gratis (oficial) | Registro oficial | 1 | Registro de solicitors de Inglaterra y Gales. |
| [GMC, Medical Register](https://www.gmc-uk.org/registration-and-licensing/our-registers) | Gratis (oficial) | Registro oficial | 1 | Registro oficial de médicos del Reino Unido. |
| [Rightmove](https://www.rightmove.co.uk/) | De pago | Manual | 1 | Principal portal inmobiliario del Reino Unido. |
| [Bark](https://www.bark.com/) | De pago | Manual | 2 | Los profesionales pagan créditos para responder pedidos. |
| [Doctify](https://www.doctify.com/uk) | Freemium | Reclamar | 2 | Médicos y clínicas con reseñas verificadas. |
| [Hitched](https://www.hitched.co.uk/) | Freemium | Manual | 2 | Proveedores de bodas y eventos. Mismo grupo que Casamentos.com.br. |
| [MyBuilder](https://www.mybuilder.com/) | De pago | Manual | 2 | Obras y reformas, pago por lead. |
| [OpenTable UK](https://www.opentable.co.uk/) | De pago | Manual | 2 | Reservas de restaurantes. |
| [Rated People](https://www.ratedpeople.com/) | De pago | Manual | 2 | Servicios para el hogar, pago por lead. |
| [Treatwell](https://www.treatwell.co.uk/) | Comisión | Manual | 2 | Agenda de salones y belleza. |
| [TrustATrader](https://www.trustatrader.com/) | De pago | Manual | 2 | Servicios para el hogar con verificación. Afiliación de pago. |
| [Zoopla](https://www.zoopla.co.uk/) | De pago | Manual | 2 | Portal inmobiliario británico. |
<!-- END:uk-niche -->

### Alemania

#### Generales (Alemania)

<!-- BEGIN:de-general -->
| Directorio | Modelo | Alta | Prioridad | Observación |
|---|---|---|---|---|
| [Das Örtliche](https://www.dasoertliche.de/) | Freemium | Manual | 1 | Guía telefónica local alemana, muy usada. |
| [Gelbe Seiten](https://www.gelbeseiten.de/) | Freemium | Manual | 1 | Páginas Amarillas de Alemania. El antiguo GoYellow redirige aquí. |
| [11880.com](https://www.11880.com/) | Freemium | Manual | 2 | Antes klicktel. Guía con reseñas. |
| [Das Telefonbuch](https://www.dastelefonbuch.de/) | Freemium | Manual | 2 | Guía telefónica nacional alemana. |
| [Europages (Alemanha)](https://www.europages.de/) | Freemium | Manual | 2 | Directorio B2B europeo de proveedores y fabricantes. |
| [ProvenExpert (Alemanha)](https://www.provenexpert.com/de-de/) | Freemium | Manual | 2 | Perfil de reseñas, muy usado en Alemania. |
| [Yelp Deutschland](https://www.yelp.de/) | Freemium | Reclamar | 2 | Yelp local. Perfil gratis, anuncios de pago. |
| [Cylex Deutschland](https://web2.cylex.de/) | Gratis | Manual | 3 | Misma red que Cylex Brasil. Alta gratis. |
| [golocal](https://www.golocal.de/) | Gratis | Manual | 3 | Recomendaciones locales con reseñas. |
| [Hotfrog Deutschland](https://www.hotfrog.de/) | Gratis | Manual | 3 | Misma red que Hotfrog Brasil. Alta gratis. |
| [KennstDuEinen](https://www.kennstdueinen.de/) | Freemium | Manual | 3 | Directorio con reseñas de clientes. |
| [Stadtbranchenbuch](https://www.stadtbranchenbuch.com/) | Gratis | Manual | 3 | Guía de empresas por ciudad. |
| [wer kennt den BESTEN](https://www.werkenntdenbesten.de/) | Gratis | Automático | 3 | Reúne reseñas de otros portales. |
| [YellowMap](https://www.yellowmap.de/) | Gratis | Manual | 3 | Guía de empresas con mapa. |
<!-- END:de-general -->

#### Nicho (Alemania)

<!-- BEGIN:de-niche -->
| Directorio | Modelo | Alta | Prioridad | Observación |
|---|---|---|---|---|
| [anwalt.de](https://www.anwalt.de/) | Freemium | Manual | 1 | Directorio de abogados con reseñas. |
| [Bundesweites Amtliches Anwaltsverzeichnis (BRAK)](https://bravsearch.bea-brak.de/bravsearch/) | Gratis (oficial) | Registro oficial | 1 | Registro oficial de abogados de Alemania. |
| [Doctolib Deutschland](https://www.doctolib.de/) | De pago | Manual | 1 | Agenda en línea de médicos, con perfil público. |
| [ImmoScout24](https://www.immobilienscout24.de/) | De pago | Manual | 1 | Principal portal inmobiliario de Alemania. |
| [jameda](https://www.jameda.de/) | Freemium | Reclamar | 1 | Principal portal de reseñas de médicos de Alemania. |
| [Tripadvisor Deutschland](https://www.tripadvisor.de/) | Freemium | Reclamar | 1 | Restaurantes, hoteles y paseos. Reclama la ficha. |
| [immowelt](https://www.immowelt.de/) | De pago | Manual | 2 | Portal inmobiliario alemán. |
| [MyHammer](https://www.my-hammer.de/) | De pago | Manual | 2 | Oficios y reformas, pago por pedido. |
| [Treatwell Deutschland](https://www.treatwell.de/) | Comisión | Manual | 2 | Agenda de salones y belleza. |
<!-- END:de-niche -->

### Francia

#### Generales (Francia)

<!-- BEGIN:fr-general -->
| Directorio | Modelo | Alta | Prioridad | Observación |
|---|---|---|---|---|
| [Annuaire des Entreprises (data.gouv.fr)](https://annuaire-entreprises.data.gouv.fr/) | Gratis (oficial) | Registro oficial | 1 | Datos oficiales de empresas (SIREN, SIRET, dirección). El NAP debe coincidir. |
| [PagesJaunes](https://www.pagesjaunes.fr/) | Freemium | Manual | 1 | Páginas Amarillas de Francia, la guía más usada del país. |
| [118000.fr](https://www.118000.fr/) | Freemium | Manual | 2 | Guía telefónica de empresas y profesionales. |
| [Europages (França)](https://www.europages.fr/) | Freemium | Manual | 2 | Directorio B2B europeo de proveedores y fabricantes. |
| [Kompass France](https://fr.kompass.com/) | Freemium | Manual | 2 | Directorio B2B internacional con sección francesa. |
| [Yelp France](https://www.yelp.fr/) | Freemium | Reclamar | 2 | Yelp local. Perfil gratis, anuncios de pago. |
| [Cylex France](https://www.cylex-locale.fr/) | Gratis | Manual | 3 | Misma red que Cylex Brasil. Alta gratis. |
| [Hotfrog France](https://www.hotfrog.fr/) | Gratis | Manual | 3 | Misma red que Hotfrog Brasil. Alta gratis. |
| [Jaccede](https://www.jaccede.com/) | Gratis | Manual | 3 | Guía colaborativa de accesibilidad de los lugares. |
| [L'Annuaire](https://www.lannuaire.fr/) | Gratis | Manual | 3 | Está en el top de Whitespark para el país. |
| [Manageo](https://www.manageo.fr/) | Freemium | Automático | 3 | Datos de empresas (SIRET, balances). Ficha automática. |
| [MisterWhat France](https://www.misterwhat.fr/) | Gratis | Automático | 3 | Ficha automática. Revisa los datos. |
| [Opendi France](https://www.opendi.fr/) | Freemium | Manual | 3 | Está en el top de Whitespark para el país. |
<!-- END:fr-general -->

#### Nicho (Francia)

<!-- BEGIN:fr-niche -->
| Directorio | Modelo | Alta | Prioridad | Observación |
|---|---|---|---|---|
| [Annuaire des avocats de France (CNB)](https://cnb.avocat.fr/annuaire-des-avocats-de-france) | Gratis (oficial) | Registro oficial | 1 | Registro nacional de abogados de Francia. |
| [Doctolib](https://www.doctolib.fr/) | De pago | Manual | 1 | Principal agenda de salud en línea de Francia. |
| [SeLoger](https://www.seloger.com/) | De pago | Manual | 1 | Principal portal inmobiliario de Francia. |
| [TheFork France](https://www.thefork.fr/) | Comisión | Manual | 1 | Reservas de restaurantes. TheFork nació en Francia (LaFourchette). |
| [Tripadvisor France](https://www.tripadvisor.fr/) | Freemium | Reclamar | 1 | Restaurantes, hoteles y paseos. Reclama la ficha. |
| [leboncoin](https://www.leboncoin.fr/) | Freemium | Manual | 2 | Clasificados con página de anunciante profesional. |
| [Mariages.net](https://www.mariages.net/) | Freemium | Manual | 2 | Proveedores de bodas y eventos. Mismo grupo que Casamentos.com.br. |
| [Travaux.com](https://www.travaux.com/) | De pago | Manual | 2 | Oficios y reformas, pago por pedido. |
| [StarOfService](https://www.starofservice.com/) | De pago | Manual | 3 | Servicios para el hogar y profesionales. Pago por pedido. |
<!-- END:fr-niche -->

### Italia

#### Generales (Italia)

<!-- BEGIN:it-general -->
| Directorio | Modelo | Alta | Prioridad | Observación |
|---|---|---|---|---|
| [PagineGialle](https://www.paginegialle.it/) | Freemium | Manual | 1 | Páginas Amarillas de Italia. |
| [Registro Imprese](https://www.registroimprese.it/) | Gratis (oficial) | Registro oficial | 1 | Registro oficial de las cámaras de comercio. El NAP debe coincidir. |
| [Europages (Itália)](https://www.europages.it/) | Freemium | Manual | 2 | Directorio B2B europeo de proveedores y fabricantes. |
| [Virgilio](https://www.virgilio.it/) | Freemium | Manual | 2 | Portal de Italiaonline, mismo grupo que PagineGialle. |
| [Yelp Italia](https://www.yelp.it/) | Freemium | Reclamar | 2 | Yelp local. Perfil gratis, anuncios de pago. |
| [Cylex Italia](https://www.cylex-italia.it/) | Gratis | Manual | 3 | Misma red que Cylex Brasil. Alta gratis. |
| [Hotfrog Italia](https://www.hotfrog.it/) | Gratis | Manual | 3 | Misma red que Hotfrog Brasil. Alta gratis. |
| [MisterImprese](https://www.misterimprese.it/) | Gratis | Automático | 3 | Ficha automática. Revisa los datos. |
| [Opendi Italia](https://www.opendi.it/) | Freemium | Manual | 3 | Está en el top de Whitespark para el país. |
<!-- END:it-general -->

#### Nicho (Italia)

<!-- BEGIN:it-niche -->
| Directorio | Modelo | Alta | Prioridad | Observación |
|---|---|---|---|---|
| [Consiglio Nazionale Forense (Albo avvocati)](https://www.consiglionazionaleforense.it/) | Gratis (oficial) | Registro oficial | 1 | Consejo nacional de la abogacía, con el registro oficial. |
| [Immobiliare.it](https://www.immobiliare.it/) | De pago | Manual | 1 | Principal portal inmobiliario de Italia. |
| [MioDottore](https://www.miodottore.it/) | Freemium | Reclamar | 1 | La Doctoralia de Italia. Perfil gratis, agenda y destacado de pago. |
| [TheFork Italia](https://www.thefork.it/) | Comisión | Manual | 1 | Reservas de restaurantes. |
| [Tripadvisor Italia](https://www.tripadvisor.it/) | Freemium | Reclamar | 1 | Restaurantes, hoteles y paseos. Reclama la ficha. |
| [idealista Italia](https://www.idealista.it/) | De pago | Manual | 2 | Portal inmobiliario. |
| [iDoctors](https://www.idoctors.it/) | De pago | Manual | 2 | Agenda en línea de médicos. |
| [Instapro](https://www.instapro.it/) | De pago | Manual | 2 | Oficios y reformas, pago por pedido. |
| [Matrimonio.com](https://www.matrimonio.com/) | Freemium | Manual | 2 | Proveedores de bodas y eventos. Mismo grupo que Casamentos.com.br. |
| [ProntoPro](https://www.prontopro.it/) | De pago | Manual | 2 | Servicios para el hogar y profesionales. Pago por pedido. |
<!-- END:it-niche -->

### Canadá

#### Generales (Canadá)

<!-- BEGIN:ca-general -->
| Directorio | Modelo | Alta | Prioridad | Observación |
|---|---|---|---|---|
| [Better Business Bureau (Canadá)](https://www.bbb.org/ca) | Freemium | Manual | 1 | Perfil gratis, acreditación de pago. Señal de confianza. |
| [Corporations Canada](https://ised-isde.canada.ca/cc/lgcy/fdrlCrpSrch.html) | Gratis (oficial) | Registro oficial | 1 | Registro federal de empresas. Las provinciales están en el registro de la provincia. |
| [YellowPages.ca](https://www.yellowpages.ca/) | Freemium | Manual | 1 | Páginas Amarillas de Canadá (inglés y francés). |
| [Yelp Canada](https://www.yelp.ca/) | Freemium | Reclamar | 1 | Yelp local. Perfil gratis, anuncios de pago. |
| [n49 (Canadá)](https://www.n49.com/) | Gratis | Manual | 2 | Directorio canadiense con reseñas. |
| [CanadianPlanet](https://www.canadianplanet.net/) | Gratis | Manual | 3 | Alta gratis. |
| [Cylex Canada](https://www.cylex-canada.ca/) | Gratis | Manual | 3 | Misma red que Cylex Brasil. Alta gratis. |
| [Find-Open](https://www.find-open.com/) | Gratis | Automático | 3 | Horarios de apertura. Ficha automática. |
| [Fyple Canada](https://www.fyple.ca/) | Gratis | Manual | 3 | Alta gratis. |
| [GoldBook](https://www.goldbook.ca/) | Gratis | Manual | 3 | Está en el top de Whitespark para el país. |
| [Hotfrog Canada](https://www.hotfrog.ca/) | Gratis | Manual | 3 | Misma red que Hotfrog Brasil. Alta gratis. |
| [Lacartes](https://www.lacartes.com/) | Gratis | Manual | 3 | Alta gratis. |
| [MapQuest](https://www.mapquest.com/) | Gratis | Reclamar | 3 | Mapa que aún se usa en Norteamérica. |
| [MisterWhat Canada](https://ca.misterwhat.com/) | Gratis | Automático | 3 | Ficha automática. Revisa los datos. |
| [MySheriff](https://mysheriff.ca/) | Gratis | Manual | 3 | Alta gratis. |
| [Opendi Canada](https://www.opendi.ca/) | Freemium | Manual | 3 | Está en el top de Whitespark para el país. |
<!-- END:ca-general -->

#### Nicho (Canadá)

<!-- BEGIN:ca-niche -->
| Directorio | Modelo | Alta | Prioridad | Observación |
|---|---|---|---|---|
| [HomeStars](https://homestars.com/) | De pago | Manual | 1 | Servicios para el hogar con reseñas. Afiliación de pago. |
| [Law Society of Ontario](https://lso.ca/) | Gratis (oficial) | Registro oficial | 1 | Directorio oficial de abogados de Ontario. Cada provincia tiene su colegio. |
| [RateMDs](https://www.ratemds.com/) | Freemium | Reclamar | 1 | Reseñas de médicos y dentistas. |
| [REALTOR.ca](https://www.realtor.ca/) | Solo socios | Registro oficial | 1 | Portal de la asociación de corredores. Solo miembros de CREA. |
| [Tripadvisor Canada](https://www.tripadvisor.ca/) | Freemium | Reclamar | 1 | Restaurantes, hoteles y paseos. Reclama la ficha. |
| [OpenTable Canada](https://www.opentable.ca/) | De pago | Manual | 2 | Reservas de restaurantes. |
| [WeddingWire Canada](https://www.weddingwire.ca/) | Freemium | Manual | 2 | Proveedores de bodas y eventos. Mismo grupo que Casamentos.com.br. |
<!-- END:ca-niche -->

### Japón

Japón tiene plataformas propias, en japonés. La mayoría bloquea el acceso automatizado, así que se revisaron por nombre y por las fuentes del [Método](#método). Yahoo! Loco, que fue referencia, cerró el servicio.

#### Generales (Japón)

<!-- BEGIN:jp-general -->
| Directorio | Modelo | Alta | Prioridad | Observación |
|---|---|---|---|---|
| [iタウンページ (iTownpage, NTT)](https://itp.ne.jp/) | Freemium | Manual | 1 | La guía telefónica oficial de NTT, la base local más tradicional de Japón. |
| [エキテン (Ekiten)](https://www.ekiten.jp/) | Freemium | Reclamar | 1 | Guía de tiendas y servicios con reseñas. |
| [法人番号公表サイト (Corporate Number, NTA)](https://www.houjin-bangou.nta.go.jp/) | Gratis (oficial) | Registro oficial | 1 | Registro oficial del número corporativo. Nombre y dirección deben coincidir con el NAP. |
| [Yelp Japan](https://www.yelp.co.jp/) | Freemium | Reclamar | 3 | Yelp local. Perfil gratis, anuncios de pago. |
<!-- END:jp-general -->

#### Nicho (Japón)

<!-- BEGIN:jp-niche -->
| Directorio | Modelo | Alta | Prioridad | Observación |
|---|---|---|---|---|
| [SUUMO](https://suumo.jp/) | De pago | Manual | 1 | Principal portal inmobiliario de Japón. |
| [ホットペッパーグルメ (Hot Pepper Gourmet)](https://www.hotpepper.jp/) | De pago | Manual | 1 | Restaurantes, con reservas. |
| [ホットペッパービューティー (Hot Pepper Beauty)](https://beauty.hotpepper.jp/) | De pago | Manual | 1 | La principal agenda de salones y belleza de Japón. |
| [弁護士ドットコム (Bengo4.com)](https://www.bengo4.com/) | Freemium | Manual | 1 | El principal directorio de abogados de Japón. |
| [食べログ (Tabelog)](https://tabelog.com/) | Freemium | Reclamar | 1 | La principal guía de restaurantes de Japón. |
| [Caloo](https://caloo.jp/) | Gratis | Automático | 2 | Reseñas de hospitales y clínicas. |
| [LIFULL HOME'S](https://www.homes.co.jp/) | De pago | Manual | 2 | Portal inmobiliario japonés. |
| [Retty](https://retty.me/) | Freemium | Reclamar | 2 | Restaurantes con reseñas de usuarios identificados. |
| [Tripadvisor Japan](https://www.tripadvisor.jp/) | Freemium | Reclamar | 2 | Restaurantes, hoteles y paseos. Reclama la ficha. |
| [病院なび (Byoinnavi)](https://byoinnavi.jp/) | Freemium | Reclamar | 2 | Guía de hospitales y clínicas. |
<!-- END:jp-niche -->

### Paraguay

Paraguay casi no tiene guía local propia activa: los dominios de páginas amarillas y guía telefónica paraguayos ya no resuelven. Allí, las plataformas globales (Google, Bing, Apple, Facebook) hacen casi todo el trabajo, junto con los registros oficiales de abajo.

#### Generales (Paraguay)

<!-- BEGIN:py-general -->
| Directorio | Modelo | Alta | Prioridad | Observación |
|---|---|---|---|---|
| [DNIT (antiga SET), consulta de RUC](https://www.dnit.gov.py/) | Gratis (oficial) | Registro oficial | 1 | Registro tributario oficial (RUC). La antigua SET redirige a la DNIT. |
| [Cybo (Paraguai)](https://www.cybo.com/PY/) | Gratis | Reclamar | 2 | Directorio global armado automáticamente, con sección de Paraguay. Reclama y corrige. |
| [Infobel (Paraguai)](https://www.infobel.com/es/paraguay) | Gratis | Automático | 3 | Directorio internacional con sección de Paraguay. |
<!-- END:py-general -->

#### Nicho (Paraguay)

<!-- BEGIN:py-niche -->
| Directorio | Modelo | Alta | Prioridad | Observación |
|---|---|---|---|---|
| [Corte Suprema de Justicia (matrícula de abogados)](https://www.pj.gov.py/) | Gratis (oficial) | Registro oficial | 1 | La matrícula de abogados la otorga la Corte Suprema. |
| [InfoCasas Paraguay](https://www.infocasas.com.py/) | De pago | Manual | 1 | Principal portal inmobiliario de Paraguay. |
<!-- END:py-niche -->

## Directorios para blogs

Para blogs, la cita NAP pesa poco: lo que cuenta es que te encuentren lectores y quienes arman listas de referencia. La investigación no encontró ningún directorio de blogs en portugués o español todavía activo; los que existían están en [Evaluados y descartados](#evaluados-y-descartados). Evita los sitios que venden cientos de "blog submissions": Google puede leerlo como esquema de enlaces.

<!-- BEGIN:blogs -->
| Directorio | Modelo | Alta | Prioridad | Observación |
|---|---|---|---|---|
| [Feedspot](https://bloggers.feedspot.com/) | Freemium | Editorial | 1 | Listas de mejores blogs por tema y país, Brasil incluido. La inclusión es editorial; puedes sugerir tu blog. |
| [Blogarama](https://www.blogarama.com/) | Freemium | Manual | 2 | Uno de los directorios de blogs más antiguos aún activos. Alta gratis por categoría. |
| [Google Publisher Center](https://publishercenter.google.com/) | Gratis | Manual | 2 | Para blogs de noticias: gestiona cómo aparece la publicación en Google News. No garantiza la inclusión. |
| [Blog Flux](https://www.blogflux.com/) | Gratis | Manual | 3 | Directorio de blogs antiguo, todavía en línea. |
| [Blogging Fusion](https://www.bloggingfusion.com/) | Freemium | Manual | 3 | Directorio de blogs y empresas. |
| [Flipboard](https://flipboard.com/) | Gratis | Manual | 3 | Agregador que acepta el feed RSS del blog como fuente. |
| [OnTopList](https://www.ontoplist.com/) | Freemium | Manual | 3 | Directorio de blogs y de empresas locales. |
<!-- END:blogs -->

## Evaluados y descartados

Sitios sugeridos o encontrados en la investigación que no entraron en la
lista, con el motivo. Sirve para no perder tiempo con ellos.

<!-- BEGIN:excluded -->
| Sitio | Por qué quedó fuera |
|---|---|
| Habitissimo Brasil (habitissimo.com.br) | El dominio no resolvió en la verificación. |
| TheFork Brasil (thefork.com.br) | Redirige a TheFork Portugal. |
| Elo7 (elo7.com.br) | La portada respondió 404 en la verificación. |
| Factual (factual.com) | Absorbido por Foursquare, el sitio no responde. |
| Apple Maps Connect (register.apple.com/placesonmaps), apple.com/br/maps | Redirigen a Apple Business Connect o son páginas de producto. Usa Apple Business Connect. |
| pt.foursquare.com/city-guide | Guía para el consumidor. El alta es la de Foursquare. |
| Tuugo, Infoisinfo, Brazilfirmas, Yellow.place, apoienegocioslocais.listaamarela.com.br | No respondieron en la verificación. Pueden bloquear robots; revísalos en el navegador antes de descartarlos. |
| Buscabox (buscabox.com) | Dominio en venta. |
| Empresas & Negócios (empresasenegocios.com.br) | Pasó a ser portal de noticias, ya no es directorio. |
| Conexão Mercado (conexaomercado.com.br) | Revendedor autorizado de TeleListas, no es directorio propio. |
| Serviços PT (servicospt.com) | Enfocado en Portugal. |
| Mercado Livre, Infobel | Mercado Livre es marketplace, no directorio NAP. Infobel bloqueó la verificación y se usa poco en Brasil. |
| Cataloxy, Bizidex, eBusinessPages, GlobalCatalog, Cityfos | Caídos o con error (404, 520, 522 o sin respuesta) en la verificación. |
| Medium, Quora, Issuu, Evernote, JustPaste.it, Rentry, Penzu, Pearltrees, Speaker Deck, Behance, 500px, Unsplash, Blurb, 4shared, ZeeMaps | Plataformas de publicación, archivos o imágenes. No son directorios ni llevan NAP estructurado. |
| USAStorefronts, USAFeatured, USAPromoted, USACategories, AnnounceAmerica, usnetads, hot-web-ads, freeads24, bizlistusa e businesslistus (subdomínios por cidade) | Redes de clasificados y páginas por ciudad hechas en masa. Poco valor y aspecto de esquema de enlaces. |
| 4mark.net, AniBookmark, Postingzz, LinkCentre, Dreevoo, Zumvu, Flokii, StartUs, Trueen, Travelful, Teleadreson, WebForCompany, TopGoogle, TopSEOBrands, SEMFirms, 40Billion, Elbida, EarthMom, BizBangBoom, PeepLocal, CGMimm, Directory2020, BizMaker, BizMakersAmerica, NextBizThing, NextBizMaker, DennisDemo, FixerHub, Dyrectory, CargoDirectory, gocommercially, 1BusinessWorld, BusinessListingPlus, CompanyListingNYC, A-Z Business Finder, BubbleLife, Bunity, WhoDoYou, AskMap, YPlocal, Zipleaf, Webwiki, Tradeford, AddonBiz | Marcadores, directorios de enlaces o listas pequeñas sin audiencia propia, o sin cobertura real de EE. UU. No suman como cita local. |
| Metroo.es, 11811.es | Metroo muestra una página por defecto del servidor; 11811.es no resuelve. Los dos están en el top 15 antiguo de Whitespark para España. |
| Doctoralia Portugal, Doctoralia Argentina | No respondieron en la verificación, ni siquiera en el navegador. |
| Scoot, ThePhoneBook (BT), Central Index, Tipped, Touch Local, Wampit, CityVisitor, iBegin | Fuentes del Reino Unido en Whitespark que no resuelven, no conectan o tienen certificado inválido. |
| Cédula Profesional (SEP, México), RNPI (Superintendencia de Salud, Chile) | Registros oficiales que no conectaron desde Brasil. Pueden bloquear el acceso desde el exterior; revísalos desde el país. |
| Bloglovin, Technorati, BlogCatalog, Blog Directory (blogdirectory.ws), Alltop | Bloglovin está en "coming soon", Technorati ya no es directorio de blogs, BlogCatalog tiene certificado inválido, blogdirectory.ws da error 500 y Alltop pasó a curaduría de noticias con IA. |
| Achei no Brasil, Blogs Brasil, TopBlog, blogs.com.br, Blogs.pt, Bitácoras, Blogs Mexicanos | Directorios de blogs en portugués y español caídos, en venta, vacíos o convertidos en otro sitio. |
| GoYellow, Ourbis | GoYellow redirige a Gelbe Seiten; Ourbis anuncia su cierre. |
| Yahoo! ロコ (Yahoo! Loco), goo | Yahoo! Loco muestra un aviso de fin del servicio; goo no resuelve. |
| local.fr, websites.ca, FoundLocally, CanadaOne, FindHere | Fuentes antiguas de Whitespark que hoy son agencias web, un sitio de contenido o una página sin directorio. |
| Gurunavi, Handelsregister, OpenTable Deutschland, ProfileCanada, TheBlurb | No respondieron en la verificación, ni en el navegador, o tienen certificado inválido. Algunos pueden bloquear el acceso desde el exterior. |
| Páginas Amarillas Paraguay, Guía Telefónica PY, Doctoralia PY, Tripadvisor PY, Cylex PY, Hotfrog PY, Clasipar, Hendyla | Dominios paraguayos que no resuelven, tienen certificado inválido o pasaron a ser tienda en línea (Hendyla redirige a Umarket). Paraguay casi no tiene guía local propia activa. |
<!-- END:excluded -->

## NAP coherente

- Escribe el nombre de la empresa igual en todas partes, sin palabra clave
  añadida.
- Usa un solo formato de dirección (calle, número, complemento, barrio,
  ciudad, estado y CEP) y un solo teléfono principal con código de área.
- Un negocio sin dirección pública (área de servicio) no debe inventarla.
  Prefiere directorios que permitan ocultar la dirección.
- Cuando la empresa cambia de dirección o de teléfono, actualiza primero
  Google y la Receita Federal y después los directorios, por prioridad.
- Dos fichas de la misma empresa en un mismo directorio confunden. Pide que
  eliminen la duplicada.

## Directorios y búsqueda con IA (GEO y AEO)

Asistentes como ChatGPT, Gemini, Perplexity y el AI Mode de Google arman la
respuesta con páginas que encuentran en la búsqueda. Una ficha completa y
coherente en un directorio que ya posiciona para tu servicio en tu ciudad
aumenta la probabilidad de que la empresa entre en esa respuesta. No hay
garantía: esta lista no afirma qué directorios cita cada IA.

Para saber qué directorios aparecen en tu caso, haz en las IA las preguntas
reales de tus clientes, anota los dominios citados y repite en rondas. El
[geo-measurement-protocol](https://github.com/LucasFerrazSEO/geo-measurement-protocol)
describe el método, y el
[citation-round-logger](https://github.com/LucasFerrazSEO/citation-round-logger)
registra las rondas.

Vincula las fichas más importantes al sitio con el `sameAs` del JSON-LD de
la organización. El [entity-sameas-check](https://github.com/LucasFerrazSEO/entity-sameas-check)
comprueba que esos perfiles sigan existiendo.

## Preguntas frecuentes

**¿Darse de alta en directorios todavía ayuda al SEO local?**
Ayuda como confirmación de que la empresa existe, está en esa dirección y
ofrece ese servicio. En Google Maps pesan más el Perfil de Empresa de
Google, la proximidad y las reseñas. Los directorios de nicho fuertes
también traen clientes directos, no solo señal.

**¿En cuántos directorios tengo que estar?**
No hay un número correcto. Empieza por las plataformas y los directorios de
prioridad 1 de tu nicho. Decenas de altas en guías pequeñas pesan menos que
una ficha completa y con reseñas en un directorio que el cliente usa.

**¿Los directorios gratis son realmente gratis?**
El alta básica sí. Muchos venden destacado, sellos o anuncios, y algunos
llaman para ofrecer un plan de pago después del alta. Nada de eso es
necesario para la cita NAP.

**¿Y los sitios de altas masivas o de marcadores?**
Quedaron fuera. No tienen audiencia propia, no llevan NAP estructurado y
pueden parecer un esquema de enlaces. Ver
[Evaluados y descartados](#evaluados-y-descartados).

**¿Puedo usar esta lista con mis clientes?**
Sí, también comercialmente, citando la fuente (CC BY 4.0).

## Limitaciones

- El modelo de cobro se leyó en la página del directorio o viene del
  conocimiento del mercado en la fecha de la verificación. Los planes
  cambian.
- Una URL que respondió no garantiza que el alta esté abierta para todo tipo
  de empresa. Algunos sitios bloquean robots (respuestas 403 o 429) y se
  mantuvieron porque abren en el navegador.
- Las observaciones son cortas a propósito y no describen todas las
  funciones de cada directorio.
- La prioridad es una recomendación general. En un nicho, el directorio del
  nicho puede valer más que una plataforma general.
- La lista no mide qué directorios cita cada IA. Eso cambia por pregunta,
  ciudad y fecha, y debe medirse en tu caso.

## Método

Un directorio entra en la lista solo si todo esto es cierto:

1. **Muestra el nombre de la empresa y al menos el teléfono o la dirección**
   en una página propia, o es un registro oficial de la profesión.
2. **Atiende a empresas en Brasil**, o en EE. UU. en la sección de EE. UU.
3. **Respondió en la verificación**, o solo bloqueó al robot y abre en el
   navegador.
4. **Tiene audiencia o función propia**: la gente lo usa para buscar
   empresas, alimenta datos de otros servicios o confirma un registro
   profesional.

Las fuentes de partida fueron las listas de citas de Whitespark para Brasil, España, el Reino Unido, Alemania, Francia, Italia y Canadá (Portugal, México, Argentina, Chile, Japón y Paraguay no tienen lista allí),
investigación por nicho y dos listas enviadas por el autor, una de Brasil y
una de EE. UU. Cada URL se abrió por script el 2026-12-17, siguiendo
redirecciones, para comprobar que responde y adónde lleva. Así la
investigación encontró, por ejemplo, TeleListas redirigiendo a Buscja,
DogHero a Petlove y TheFork Brasil a Portugal.

Última verificación: 2026-12-17.

## Formatos de archivo

| Archivo | Qué contiene |
|---|---|
| [`data/diretorios.json`](data/diretorios.json) | Fuente única de la lista: categorías, directorios y sitios descartados, con observaciones en portugués, inglés y español |
| [`data/diretorios.csv`](data/diretorios.csv) | Los mismos directorios en CSV, generado a partir del JSON, para hojas de cálculo |
| [`scripts/build.py`](scripts/build.py) | Valida el JSON y genera el CSV y las tablas de los tres README. Solo biblioteca estándar de Python |

Para cambiar la lista, edita el JSON y ejecuta:

```
python scripts/build.py
```

GitHub Actions ejecuta `python scripts/build.py --check` en cada push y pull
request, y falla si el CSV o los README están desactualizados.

## Más información

Estas páginas están escritas en portugués de Brasil.

- [O que é SEO local](https://lucasferrazseo.com/glossario/seo-local/) (entrada del glosario de Lucas Ferraz SEO): qué es el SEO local y en qué se diferencia del SEO tradicional.
- [NAP no SEO local](https://lucasferrazseo.com/glossario/nap/) (entrada del glosario de Lucas Ferraz SEO): qué es el NAP y qué revisa Google en Maps.
- [O que é o Google Perfil da Empresa](https://lucasferrazseo.com/glossario/google-perfil-da-empresa/) (entrada del glosario de Lucas Ferraz SEO): qué es el Perfil de Empresa de Google y qué cambió.
- [O que é GEO (Generative Engine Optimization)?](https://lucasferrazseo.com/glossario/geo/) (entrada del glosario de Lucas Ferraz SEO): qué es GEO, en qué se diferencia del SEO y cómo se mide la citación por IA.

## Repositorios relacionados

Otros repositorios de código abierto del mismo autor:

- [schema-org-templates-br](https://github.com/LucasFerrazSEO/schema-org-templates-br): plantillas de JSON-LD para empresas brasileñas, con dirección y teléfono en formato de Brasil.
- [Google-Taxonomies-EN-PT-ES](https://github.com/LucasFerrazSEO/Google-Taxonomies-EN-PT-ES): categorías del Perfil de Empresa de Google en inglés, portugués y español.
- [entity-sameas-check](https://github.com/LucasFerrazSEO/entity-sameas-check): audita los perfiles del `sameAs` en el JSON-LD de la organización.
- [geo-measurement-protocol](https://github.com/LucasFerrazSEO/geo-measurement-protocol): protocolo abierto para medir la citación de marcas por IA.
- [citation-round-logger](https://github.com/LucasFerrazSEO/citation-round-logger): registra rondas de citación en IA y calcula el share of voice.
- [website-seo-geo-checklists](https://github.com/LucasFerrazSEO/website-seo-geo-checklists): 20 checklists verificables para crear y mantener sitios web, cada ítem vinculado a documentación primaria.

## Cómo contribuir

Las sugerencias de directorios, las correcciones de precio o de URL y los
avisos de sitios fuera de línea son bienvenidos. Consulta el
[CONTRIBUTING.md](CONTRIBUTING.md) (en inglés) para los criterios y el
formato de una sugerencia.

## Autor

[Lucas Ferraz](https://lucasferraz.com) es especialista en SEO, desarrollo de sitios web y Generative Engine Optimization y fundador de [Lucas Ferraz SEO](https://lucasferrazseo.com). ORCID: [0009-0004-1265-7226](https://orcid.org/0009-0004-1265-7226).

## Licencia

El contenido de la lista (tablas, observaciones, CSV y JSON) está bajo
[Creative Commons Atribución 4.0 Internacional (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/deed.es),
ver [LICENSE](LICENSE). El script está bajo la licencia MIT, ver
[LICENSE-CODE](LICENSE-CODE). Cada directorio listado es un servicio de
terceros con sus propios términos.
