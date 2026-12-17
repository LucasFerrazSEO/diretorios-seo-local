**English** · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md)

# diretorios-seo-local

[![Content: CC BY 4.0](https://img.shields.io/badge/Content-CC%20BY%204.0-lightgrey.svg)](LICENSE) [![Code: MIT](https://img.shields.io/badge/Code-MIT-yellow.svg)](LICENSE-CODE) [![validate](https://github.com/LucasFerrazSEO/diretorios-seo-local/actions/workflows/validate.yml/badge.svg)](https://github.com/LucasFerrazSEO/diretorios-seo-local/actions/workflows/validate.yml)

A curated list of **Brazilian business directories for local SEO**, NAP
citations (name, address and phone), AEO and GEO. Directories are split into
**general** (map platforms, business guides, reputation, CNPJ data sites)
and **niche** (law, health, accounting, agencies, real estate, restaurants,
home services and more). Each one has a link, pricing model (free,
freemium, paid, commission), listing type (manual, claim, automatic,
official record, editorial), a priority from 1 to 3 and a short note. There
is also a **United States** section for Brazilians with a business there,
and a list of the sites that were evaluated and left out, with the reason.

Created and maintained by [Lucas Ferraz](https://lucasferraz.com), SEO and Generative Engine Optimization specialist in Brazil, with content under CC BY 4.0 and code under the MIT license. To cite it, use **Cite this repository** on GitHub (`CITATION.cff`).

## At a glance

| | |
|---|---|
| What it is | Curated list of directories for local citations (NAP) of businesses in Brazil, with a US section |
| Who it is for | Local SEO professionals, agencies and business owners who need to list a business in the right places |
| Problem it solves | Knowing which directories are worth a listing, where to start, what they cost and which ones went offline or became something else |
| What it includes | 122 directories (93 in Brazil, 29 in the US) in tables by category, with the same content in CSV and JSON |
| Content language | Brazilian Portuguese, with English and Spanish versions |
| Related surfaces | Google Maps, Google Business Profile, Bing Places, Apple Maps, AI Overviews, AI Mode, ChatGPT, Gemini, Copilot |
| Limitations | Pricing changes, and a URL that answered when checked does not prove sign-up is open. See [Limitations](#limitations) |
| License | Content CC BY 4.0, code MIT |
| Author | [Lucas Ferraz](https://lucasferraz.com) ([ORCID](https://orcid.org/0009-0004-1265-7226)), founder of [Lucas Ferraz SEO](https://lucasferrazseo.com), an SEO and GEO agency based in Belo Horizonte, Brazil, that serves companies across Brazil and Brazilians with a business in any country |
| How to cite | `Cite this repository` (`CITATION.cff`), stable ids such as `apontador` or `jusbrasil` |

## Contents

- [At a glance](#at-a-glance)
- [Directories by section](#directories-by-section)
- [How to read the tables](#how-to-read-the-tables)
- [Where to start](#where-to-start)
- [General](#general)
  - [Maps, search and AI platforms](#maps-search-and-ai-platforms)
  - [Reputation and reviews](#reputation-and-reviews)
  - [Brazilian business guides](#brazilian-business-guides)
  - [CNPJ data sites](#cnpj-data-sites)
- [Niche](#niche)
  - [Law](#law)
  - [Health](#health)
  - [Accounting](#accounting)
  - [Agencies, B2B and freelancers](#agencies-b2b-and-freelancers)
  - [Real estate](#real-estate)
  - [Restaurants and travel](#restaurants-and-travel)
  - [Home services and renovation](#home-services-and-renovation)
  - [Events, beauty, education, cars and pets](#events-beauty-education-cars-and-pets)
- [United States](#united-states)
- [Evaluated and left out](#evaluated-and-left-out)
- [Consistent NAP](#consistent-nap)
- [Directories and AI search (GEO and AEO)](#directories-and-ai-search-geo-and-aeo)
- [FAQ](#faq)
- [Limitations](#limitations)
- [Method](#method)
- [File formats](#file-formats)
- [Learn more](#learn-more)
- [Related repositories](#related-repositories)
- [Contributing](#contributing)
- [Author](#author)
- [License](#license)

## Directories by section

<!-- BEGIN:summary -->
| Section | Directories |
|---|---|
| Maps, search and AI platforms | 8 |
| Reputation and reviews | 1 |
| Brazilian business guides | 28 |
| CNPJ data sites (automatic) | 3 |
| Law | 10 |
| Health | 13 |
| Accounting | 3 |
| Agencies, B2B and freelancers | 6 |
| Real estate | 6 |
| Restaurants and travel | 4 |
| Home services and renovation | 3 |
| Events, beauty, education, cars and pets | 8 |
| United States: general | 25 |
| United States: niche | 4 |
| **Total** | **122** |
<!-- END:summary -->

## How to read the tables

- **Pricing.** Free: the basic listing costs nothing. Freemium: the listing
  is free and promotion, booking or ads are paid. Paid: no useful free
  version. Commission: the platform charges per job, order or booking.
  Partners only: requires a partner program. Free (official): a
  professional council or government record.
- **Listing.** Manual: you create the listing. Claim: the listing exists
  and you take control of it. Automatic: the site builds the listing on its
  own, from CNPJ or other sources, and your job is to correct it. Official
  record: the listing comes from a council or government registration.
  Editorial: you get in by research, vote or curation.
- **Priority.** 1: list here first. 2: after the priority 1 ones. 3: list
  if you have time, the gain is small.

## Where to start

1. Define the master NAP: name, address and phone written one way only, the
   same as in Google Business Profile.
2. Check the CNPJ record at the Brazilian tax office (Receita Federal). CNPJ
   data sites copy that address and phone without asking.
3. List on the priority 1 platforms: Google, Bing, Apple, Facebook,
   LinkedIn and Reclame Aqui.
4. List on the priority 1 directories of your niche and in the professional
   council's official record, when there is one.
5. Move on to the priority 1 and 2 Brazilian guides, and only then to
   priority 3.
6. Keep a spreadsheet with the URL of each listing, login and date. The
   [CSV](data/diretorios.csv) is a starting point.

## General

These fit any kind of business.

### Maps, search and AI platforms

<!-- BEGIN:platforms -->
| Directory | Pricing | Listing | Priority | Notes |
|---|---|---|---|---|
| [Apple Business Connect](https://businessconnect.apple.com/) | Free | Manual | 1 | Apple Maps, Siri and Spotlight. Replaced the old Apple Maps Connect (register.apple.com). |
| [Bing Places for Business](https://www.bingplaces.com/) | Free | Manual | 1 | Feeds Bing and Copilot. Bing is among the sources of ChatGPT search. Can import from Google. |
| [Perfil da Empresa no Google](https://business.google.com/br/business-profile/) | Free | Manual | 1 | Main source for Maps and the Local Pack. Feeds AI Overviews, AI Mode and Gemini. |
| [Página de empresa no LinkedIn](https://www.linkedin.com/company/setup/new/) | Free | Manual | 1 | Confirms the entity, industry and people tied to the business. Useful in JSON-LD sameAs. |
| [Página do Facebook](https://www.facebook.com/pages/create) | Free | Manual | 1 | High-authority NAP citation, crawled often. |
| [Foursquare](https://foursquare.com/) | Free | Claim | 2 | Its places database (which absorbed Factual) feeds many apps and maps. |
| [Waze](https://www.waze.com/business) | Freemium | Manual | 2 | The place is added free through the map editor. Map promotion is a paid ad (Waze Ads). |
| [Yelp](https://biz.yelp.com/) | Freemium | Claim | 3 | Little used in Brazil, but feeds third-party data. Worth more for businesses in the US. |
<!-- END:platforms -->

### Reputation and reviews

<!-- BEGIN:reputation -->
| Directory | Pricing | Listing | Priority | Notes |
|---|---|---|---|---|
| [Reclame Aqui](https://www.reclameaqui.com.br/) | Freemium | Claim | 1 | Shows up for searches like "is the company trustworthy?" and "complaints". The RA Verificada seal is paid. |
<!-- END:reputation -->

### Brazilian business guides

<!-- BEGIN:br-guides -->
| Directory | Pricing | Listing | Priority | Notes |
|---|---|---|---|---|
| [Apontador](https://www.apontador.com.br/) | Freemium | Claim | 1 | High authority, often ranks for business plus city searches. |
| [Buscja (antigo TeleListas)](https://buscja.com/) | Freemium | Manual | 1 | telelistas.net now redirects to Buscja. A traditional Brazilian directory, top 4 in Whitespark's Brazil list. |
| [EntityMark](https://entitymark.com/) | Freemium | Claim | 1 | Indexable profile with JSON-LD, a followed link to the website and every fact (tax ID, phone, website, address) shown with its official source and check date. Free listing; the paid plan adds at most 5 of 100 ranking points. |
| [Associação comercial ou CDL da cidade](https://site.cndl.org.br/) | Paid | Manual | 2 | Strong, trusted local citation. Usually requires membership. The link is CNDL, which groups the CDLs. |
| [Cylex Brasil](https://www.cylex.com.br/) | Free | Manual | 2 | In Whitespark's top 15 for Brazil. |
| [Encontra Brasil (rede Encontra)](https://www.encontrabrasil.com.br/) | Freemium | Manual | 2 | Network of 736 city guides. One listing can show up in your city's guide. |
| [Guia Fácil](https://guiafacil.com/) | Freemium | Manual | 2 | Guide to suppliers and services across Brazil. |
| [GuiaMais](https://www.guiamais.com.br/) | Freemium | Manual | 2 | Heir to the printed phone books. |
| [Lista Amarela](https://listaamarela.com.br/) | Freemium | Manual | 2 | Nationwide guide to phones and addresses. |
| [Loqal](https://loqal.com.br/) | Freemium | Manual | 2 | Rated professionals in 328 service types, from plumbers to catering, with WhatsApp contact. Free profile; pros pay R$ 5 per unlocked contact, no monthly fee or commission. |
| [Solutudo](https://www.solutudo.com.br/cadastrar) | Freemium | Manual | 2 | Free page on its own subdomain, editable any time. Paid promotion plans exist. |
| [AppLocal](https://applocal.com.br/) | Free | Claim | 3 | Pre-built listings the owner can edit: hours, payment, website and social links. |
| [Brasil Locais](https://brasillocais.com/) | Free | Manual | 3 | Business listings with reviews. |
| [Cuiket](https://www.cuiket.com.br/) | Freemium | Manual | 3 | Search engine for businesses and professionals. |
| [eGuias.net](https://eguias.net/) | Free | Manual | 3 | Online phone book. |
| [Empresas do Brasil](https://empresasdobrasil.com/) | Freemium | Manual | 3 | National business register. |
| [Guia Telefone](https://www.guiatelefone.com/) | Free | Manual | 3 | Phones and addresses by city. |
| [GuiaJá](https://guiaja.net/pt/) | Free | Manual | 3 | Phone book focused on São Paulo. |
| [Guis](https://www.guis.com.br/) | Free | Manual | 3 | Free business and service listings. |
| [Hotfrog Brasil](https://www.hotfrog.com.br/) | Free | Manual | 3 | In Whitespark's top 15 for Brazil. |
| [Lista Mais](https://www.listamais.com.br/) | Freemium | Manual | 3 | Connects users with local businesses and professionals. |
| [ListaTudo](https://listatudo.com.br/) | Freemium | Manual | 3 | Phones and businesses across Brazil. Answers without www. |
| [Local Cidade](https://localcidade.com.br/) | Free | Manual | 3 | More classifieds than directory. Weak citation. |
| [MisterWhat Brasil](https://www.misterwhat.com.br/) | Free | Automatic | 3 | Pulls data from the tax registry and often has outdated NAP. Worth correcting. |
| [Opendi Brasil](https://www.opendi.com.br/) | Freemium | Manual | 3 | In Whitespark's top 15 for Brazil. |
| [PlanetaBrasileiro](https://www.planetabrasileiro.com/) | Free | Manual | 3 | Free business listings. |
| [Página Amarela](https://paginaamarela.com.br/) | Free | Manual | 3 | Free listing. Asks for the address but lets you hide it, useful for service-area businesses. |
| [ShowMeLocal (Brasil)](https://global.showmelocal.com/country-br) | Free | Manual | 3 | International directory with a Brazil section. |
<!-- END:br-guides -->

### CNPJ data sites

They take no sign-up. They show public CNPJ data, so the way to fix them is
to update the record at the Receita Federal.

<!-- BEGIN:cnpj-data -->
| Directory | Pricing | Listing | Priority | Notes |
|---|---|---|---|---|
| [Casa dos Dados](https://casadosdados.com.br/) | Free | Automatic | 2 | Public CNPJ data. Fix it at the tax registry, not on the site. |
| [CNPJ.biz](https://cnpj.biz/) | Free | Automatic | 2 | No sign-up. Shows the CNPJ address and phone, so the tax record must match your NAP. |
| [Econodata](https://www.econodata.com.br/) | Freemium | Automatic | 3 | B2B database built from CNPJ data. Paid for whoever searches, not for the listed business. |
<!-- END:cnpj-data -->

## Niche

These fit one industry. They usually weigh more than a generic guide,
because customers search there and the pages tend to rank for specialty
plus city searches.

### Law

Every lawyer profile follows the OAB Code of Ethics and Provimento
205/2021, which governs advertising by lawyers in Brazil.

<!-- BEGIN:law -->
| Directory | Pricing | Listing | Priority | Notes |
|---|---|---|---|---|
| [CNA, Cadastro Nacional dos Advogados (OAB)](https://cna.oab.org.br/) | Free (official) | Official record | 1 | Confirms bar registration. Keep the address current with the state section. |
| [Jusbrasil (Encontre um Advogado)](https://www.jusbrasil.com.br/advogados/) | Freemium | Manual | 1 | Free profile with reviews. Very strong domain in Brazilian legal search. |
| [Análise Editorial (DNA e Advocacia)](https://analise.com/) | Paid | Editorial | 2 | DNA is paid and only lists firms registered with the OAB. The Análise Advocacia ranking is by vote. |
| [Escavador](https://www.escavador.com/) | Freemium | Automatic | 2 | Builds profiles from official gazettes and lawsuits. Claim and correct it. |
| [Âmbito Jurídico (diretório)](https://ambitojuridico.com.br/advogados/) | Free | Manual | 2 | Organized by state and city. Editing requires proof of affiliation. |
| [Chambers and Partners (Brasil)](https://chambers.com/) | Free | Editorial | 3 | International research-based ranking. Selective, an authority signal for mid and large firms. |
| [Latin Lawyer 250](https://latinlawyer.com/) | Free | Editorial | 3 | Editorial guide to leading Latin American firms. |
| [Leaders League](https://www.leadersleague.com/) | Free | Editorial | 3 | Rankings by practice area, with a Brazilian edition. |
| [Previdenciarista (diretório)](https://previdenciarista.com/) | Paid | Manual | 3 | Subscribers only, social security law. Copy follows article 28 of the OAB ethics code. |
| [The Legal 500 (Brasil)](https://www.legal500.com/) | Free | Editorial | 3 | International ranking with a Brazil section. Free, selective submission. |
<!-- END:law -->

### Health

Profiles of doctors and other health professionals follow each council's
advertising rules, such as CFM Resolution 2,336/2023 for physicians.

<!-- BEGIN:health -->
| Directory | Pricing | Listing | Priority | Notes |
|---|---|---|---|---|
| [CFM, Busca Médicos](https://portal.cfm.org.br/busca-medicos/) | Free (official) | Official record | 1 | Confirms CRM and RQE. An E-E-A-T signal for health content. |
| [CFO, consulta de dentistas](https://website.cfo.org.br/) | Free (official) | Official record | 1 | Confirms a dentist's CRO registration. |
| [CFP, Cadastro Nacional de Psicólogos](https://cadastro.cfp.org.br/) | Free (official) | Official record | 1 | Confirms a psychologist's registration. |
| [Doctoralia](https://www.doctoralia.com.br/) | Freemium | Claim | 1 | Free profile, paid booking and promotion. Has reviews and ranks for specialty plus city. Includes Doctoralia Terapia. |
| [BoaConsulta](https://www.boaconsulta.com/) | Freemium | Manual | 2 | Online booking and public profile. |
| [CFFa, fonoaudiólogos](https://fonoaudiologia.org.br/) | Free (official) | Official record | 2 | Federal council. Registration lookup is at each regional CRFa. |
| [CFN, nutricionistas](https://cfn.org.br/) | Free (official) | Official record | 2 | Federal council. Registration lookup is at each regional CRN. |
| [CNES (DataSUS)](https://cnes.datasus.gov.br/) | Free (official) | Official record | 2 | Register of health facilities and professionals. Since 2024 it accepts telehealth-only and home-care work. |
| [COFFITO, fisioterapeutas e terapeutas ocupacionais](https://www.coffito.gov.br/) | Free (official) | Official record | 2 | Federal council. Registration lookup is at each regional CREFITO. |
| [Vittude](https://vittude.com/) | Commission | Manual | 2 | Psychologists, with filters by specialty and approach. |
| [Zenklub](https://zenklub.com.br/) | Commission | Manual | 2 | Psychologists and therapists, with public profiles. |
| [Catálogo.med.br](https://www.catalogo.med.br/) | Free | Automatic | 3 | Organized by city and by condition. |
| [Psicologia Viva](https://www.psicologiaviva.com.br/) | Paid | Manual | 3 | Online therapy, psychologist profile. |
<!-- END:health -->

### Accounting

<!-- BEGIN:accounting -->
| Directory | Pricing | Listing | Priority | Notes |
|---|---|---|---|---|
| [CFC e CRCs (consulta cadastral)](https://cfc.org.br/) | Free (official) | Official record | 1 | Registration covers both the accountant and the firm's CNPJ. |
| [Conta Azul (Encontre um contador)](https://contaazul.com/encontre-contador/) | Partners only | Editorial | 2 | Only for firms in the partner program. Has pages by region. |
| [oHub](https://www.ohub.com.br/) | Freemium | Manual | 2 | B2B marketplace with 50,000+ suppliers, 2,344 in accounting. Also fits other B2B services. |
<!-- END:accounting -->

### Agencies, B2B and freelancers

<!-- BEGIN:agencies-b2b -->
| Directory | Pricing | Listing | Priority | Notes |
|---|---|---|---|---|
| [Clutch (Brasil)](https://clutch.co/br/agencies) | Freemium | Manual | 1 | Verified reviews and about 1,185 marketing agencies in Brazil. Ranks for best agency searches. |
| [GoodFirms](https://www.goodfirms.co/) | Freemium | Manual | 2 | Verified reviews and category awards. |
| [Sortlist](https://www.sortlist.com/) | Freemium | Manual | 2 | Agency marketplace with briefs. The .com.br domain did not respond, use .com. |
| [99Freelas](https://www.99freelas.com.br/) | Commission | Manual | 3 | For Brazilian freelancers. Weak NAP citation. |
| [DesignRush](https://www.designrush.com/) | Freemium | Manual | 3 | Agency rankings by service and country. |
| [Workana](https://www.workana.com/) | Commission | Manual | 3 | For freelancers. Weak NAP citation, useful entity profile. |
<!-- END:agencies-b2b -->

### Real estate

<!-- BEGIN:real-estate -->
| Directory | Pricing | Listing | Priority | Notes |
|---|---|---|---|---|
| [COFECI e CRECIs (consulta)](https://www.cofeci.gov.br/) | Free (official) | Official record | 1 | Confirms broker and agency registration. |
| [VivaReal](https://www.vivareal.com.br/) | Paid | Manual | 1 | Same group as ZAP. One plan usually publishes on both. |
| [ZAP Imóveis](https://www.zapimoveis.com.br/) | Paid | Manual | 1 | Agency page with NAP and CRECI. Plans for advertisers. |
| [Chaves na Mão](https://www.chavesnamao.com.br/) | Freemium | Manual | 2 | Property and vehicle portal. |
| [Imovelweb](https://www.imovelweb.com.br/) | Paid | Manual | 2 | Property portal with an advertiser page. |
| [OLX](https://www.olx.com.br/) | Freemium | Manual | 3 | Professional seller page for property and vehicles. Weak as a NAP citation. |
<!-- END:real-estate -->

### Restaurants and travel

<!-- BEGIN:food-travel -->
| Directory | Pricing | Listing | Priority | Notes |
|---|---|---|---|---|
| [Booking.com](https://www.booking.com/) | Commission | Manual | 1 | Essential for hotels and inns. |
| [iFood](https://parceiros.ifood.com.br/) | Commission | Manual | 1 | Shows the restaurant's address, hours and ratings. |
| [Tripadvisor](https://www.tripadvisor.com.br/) | Freemium | Claim | 1 | Ranks for best restaurants or tours in a city. |
| [Restaurant Guru](https://restaurantguru.com/) | Free | Automatic | 3 | Aggregates reviews from other sources. Claim the listing. |
<!-- END:food-travel -->

### Home services and renovation

<!-- BEGIN:home-services -->
| Directory | Pricing | Listing | Priority | Notes |
|---|---|---|---|---|
| [GetNinjas](https://www.getninjas.com.br/) | Freemium | Manual | 2 | Pros pay per lead. Sign-up includes document checks. |
| [Parafuzo](https://parafuzo.com/) | Commission | Manual | 3 | Mainly cleaning, also small repairs. |
| [Triider](https://www.triider.com.br/) | Commission | Manual | 3 | Curated home repairs and services. |
<!-- END:home-services -->

### Events, beauty, education, cars and pets

<!-- BEGIN:other-niches -->
| Directory | Pricing | Listing | Priority | Notes |
|---|---|---|---|---|
| [Casamentos.com.br](https://www.casamentos.com.br/) | Freemium | Manual | 1 | Wedding and event vendors: catering, bar, photographer, venue. |
| [Booksy](https://booksy.com/pt-br/) | Paid | Manual | 2 | Booking for barbers and beauty, with public profile. |
| [Melhor Escola](https://www.melhorescola.com.br/) | Freemium | Manual | 2 | Schools and courses with reviews. |
| [Trinks](https://www.trinks.com/) | Paid | Manual | 2 | Booking for salons and aesthetics, with public profile and reviews. |
| [Webmotors](https://www.webmotors.com.br/) | Paid | Manual | 2 | Car dealer page with NAP. |
| [iCarros](https://www.icarros.com.br/) | Paid | Manual | 3 | Car dealer page. |
| [Petlove Serviços (antigo DogHero)](https://servicos.petlove.com.br/) | Commission | Manual | 3 | doghero.com.br now redirects here. Profiles for pet sitters. |
| [Quero Bolsa](https://querobolsa.com.br/) | Partners only | Manual | 3 | Colleges and courses, through a commercial partnership. |
<!-- END:other-niches -->

## United States

For Brazilians with a business in the US. The platforms in the first table
(Google, Bing, Apple, Facebook, LinkedIn, Yelp, Foursquare) apply there
too, and Yelp becomes priority 1.

### General (US)

<!-- BEGIN:us-general -->
| Directory | Pricing | Listing | Priority | Notes |
|---|---|---|---|---|
| [Better Business Bureau (BBB)](https://www.bbb.org/) | Freemium | Manual | 1 | Free profile, paid accreditation. Strong trust signal in the US. |
| [EntityMark (EUA)](https://entitymark.com/) | Freemium | Claim | 1 | Same directory as in the Brazil section, also covering the US and Mexico: indexable profile, followed link and facts with official sources. |
| [Nextdoor](https://nextdoor.com/) | Freemium | Claim | 1 | Free business page with neighbor recommendations. Ads are paid. |
| [YP (Yellowpages.com)](https://www.yellowpages.com/) | Freemium | Manual | 1 | Free listing, paid advertising. Syndicates data to other directories. |
| [Brownbook](https://www.brownbook.net/) | Free | Manual | 2 | Global directory, open editing. |
| [ChamberofCommerce.com](https://www.chamberofcommerce.com/) | Freemium | Claim | 2 | Private business directory (not an official chamber). |
| [CitySquares](https://citysquares.com/) | Free | Manual | 2 | Local guide by neighborhood and city. |
| [Cybo](https://www.cybo.com/) | Free | Claim | 2 | Automatically built global directory. Claim and correct. |
| [EnrollBusiness](https://us.enrollbusiness.com/) | Free | Manual | 2 | Free listing by city. |
| [Hotfrog (EUA)](https://www.hotfrog.com/) | Free | Manual | 2 | Same network as Hotfrog Brazil. |
| [Manta](https://www.manta.com/) | Freemium | Claim | 2 | Directory of US small businesses. |
| [MerchantCircle](https://www.merchantcircle.com/) | Free | Manual | 2 | Local merchant network. |
| [ProvenExpert](https://www.provenexpert.com/) | Freemium | Manual | 2 | Review profile. Also serves Brazil. |
| [2FindLocal](https://www.2findlocal.com/) | Free | Manual | 3 | Free listing. |
| [CallUpContact](https://www.callupcontact.com/) | Free | Manual | 3 | Free listing. |
| [Find-Us-Here](https://www.find-us-here.com/) | Free | Manual | 3 | Free listing. |
| [FreeBusinessDirectory](https://www.freebusinessdirectory.com/) | Free | Manual | 3 | Free listing. |
| [FreeListingUSA](https://www.freelistingusa.com/) | Free | Manual | 3 | Free listing. |
| [Fyple](https://www.fyple.com/) | Free | Manual | 3 | Free listing. |
| [Hubbiz](https://hubbiz.com/) | Free | Manual | 3 | Free listing. |
| [n49](https://www.n49.com/) | Free | Manual | 3 | Stronger in Canada, covers the US. |
| [ShowMeLocal (EUA)](https://www.showmelocal.com/) | Free | Manual | 3 | Same network as the Brazil section. |
| [Storeboard](https://www.storeboard.com/) | Free | Manual | 3 | Business network with profile and posts. |
| [Tupalo](https://www.tupalo.com/) | Free | Manual | 3 | Social guide to places. |
| [Where2Go](https://www.where2go.com/) | Free | Manual | 3 | Free listing. |
<!-- END:us-general -->

### Niche (US)

<!-- BEGIN:us-niche -->
| Directory | Pricing | Listing | Priority | Notes |
|---|---|---|---|---|
| [Angi](https://www.angi.com/) | Paid | Manual | 1 | Home services. Pros pay per lead. |
| [Porch](https://porch.com/) | Freemium | Manual | 2 | Home services and renovation. |
| [Locable](https://www.locable.com/) | Freemium | Manual | 3 | Local communities and chambers of commerce. |
| [Parkbench](https://www.parkbench.com/) | Freemium | Manual | 3 | Local expert profiles by neighborhood. |
<!-- END:us-niche -->

## Evaluated and left out

Sites that were suggested or found during research but did not make the
list, with the reason. Use it to avoid wasting time on them.

<!-- BEGIN:excluded -->
| Site | Why it is not in the list |
|---|---|
| Habitissimo Brasil (habitissimo.com.br) | The domain did not resolve when checked. |
| TheFork Brasil (thefork.com.br) | Redirects to TheFork Portugal. |
| Elo7 (elo7.com.br) | The homepage returned 404 when checked. |
| Factual (factual.com) | Merged into Foursquare, the site does not respond. |
| Apple Maps Connect (register.apple.com/placesonmaps), apple.com/br/maps | Redirect to Apple Business Connect or are product pages. Use Apple Business Connect. |
| pt.foursquare.com/city-guide | Consumer guide. The listing is Foursquare's. |
| Tuugo, Infoisinfo, Brazilfirmas, Yellow.place, apoienegocioslocais.listaamarela.com.br | Did not respond when checked. They may block bots; check in a browser before dropping them for good. |
| Buscabox (buscabox.com) | Domain for sale. |
| Empresas & Negócios (empresasenegocios.com.br) | Became a news site, no longer a directory. |
| Conexão Mercado (conexaomercado.com.br) | Authorized TeleListas reseller, not a directory of its own. |
| Serviços PT (servicospt.com) | Focused on Portugal. |
| Mercado Livre, Infobel | Mercado Livre is a marketplace, not a NAP directory. Infobel blocked the check and is little used in Brazil. |
| Cataloxy, Bizidex, eBusinessPages, GlobalCatalog, Cityfos | Down or erroring (404, 520, 522 or no response) when checked. |
| Medium, Quora, Issuu, Evernote, JustPaste.it, Rentry, Penzu, Pearltrees, Speaker Deck, Behance, 500px, Unsplash, Blurb, 4shared, ZeeMaps | Publishing, file or image platforms. Not directories and carry no structured NAP. |
| USAStorefronts, USAFeatured, USAPromoted, USACategories, AnnounceAmerica, usnetads, hot-web-ads, freeads24, bizlistusa e businesslistus (subdomínios por cidade) | Classified-ad networks and mass-produced city pages. Little value and a link-scheme look. |
| 4mark.net, AniBookmark, Postingzz, LinkCentre, Dreevoo, Zumvu, Flokii, StartUs, Trueen, Travelful, Teleadreson, WebForCompany, TopGoogle, TopSEOBrands, SEMFirms, 40Billion, Elbida, EarthMom, BizBangBoom, PeepLocal, CGMimm, Directory2020, BizMaker, BizMakersAmerica, NextBizThing, NextBizMaker, DennisDemo, FixerHub, Dyrectory, CargoDirectory, gocommercially, 1BusinessWorld, BusinessListingPlus, CompanyListingNYC, A-Z Business Finder, BubbleLife, Bunity, WhoDoYou, AskMap, YPlocal, Zipleaf, Webwiki, Tradeford, AddonBiz | Bookmarking sites, link directories or small lists with no real audience, or no real US coverage. They do not count as local citations. |
<!-- END:excluded -->

## Consistent NAP

- Write the business name the same everywhere, with no keyword added to it.
- Use one address format (street, number, unit, neighborhood, city, state
  and CEP) and one main phone with area code.
- A service-area business with no public address should not invent one.
  Prefer directories that let you hide the address.
- When the business moves or changes phone, update Google and the Receita
  Federal first, then the directories in order of priority.
- Two listings of the same business in one directory cause confusion. Ask
  for the duplicate to be removed.

## Directories and AI search (GEO and AEO)

Assistants such as ChatGPT, Gemini, Perplexity and Google's AI Mode build
answers from pages they find in search. A complete, consistent listing in a
directory that already ranks for your service in your city raises the
chance that the business shows up in that answer. There is no guarantee:
this list does not claim which directories each AI cites.

To find out which directories show up for your case, run your customers'
real questions in the AIs, note the domains cited and repeat in rounds. The
[geo-measurement-protocol](https://github.com/LucasFerrazSEO/geo-measurement-protocol)
describes the method, and
[citation-round-logger](https://github.com/LucasFerrazSEO/citation-round-logger)
logs the rounds.

Link your most important listings to the site through the organization's
JSON-LD `sameAs`. [entity-sameas-check](https://github.com/LucasFerrazSEO/entity-sameas-check)
checks that those profiles still exist.

## FAQ

**Do directory listings still help local SEO?**
They help as confirmation that the business exists, is at that address and
offers that service. Google Business Profile, proximity and reviews still
weigh most in Google Maps. Strong niche directories also bring customers
directly, not just a signal.

**How many directories do I need?**
There is no right number. Start with the platforms and the priority 1
directories of your niche. Dozens of listings on small guides weigh less
than one complete listing with reviews on a directory customers actually
use.

**Are the free directories really free?**
The basic listing is. Many sell promotion, badges or ads, and some call to
offer a paid plan after you sign up. None of that is needed for the NAP
citation.

**What about mass listing or bookmarking sites?**
They were left out. They have no audience of their own, carry no
structured NAP and can look like a link scheme. See
[Evaluated and left out](#evaluated-and-left-out).

**Can I use this list with my clients?**
Yes, commercially too, as long as you credit the source (CC BY 4.0).

## Limitations

- Pricing was read on the directory's page or comes from market knowledge
  on the check date. Plans change.
- A URL that answered does not prove sign-up is open to every kind of
  business. Some sites block bots (403 or 429 responses) and were kept
  because they open in a browser.
- Notes are short on purpose and do not describe every feature of each
  directory.
- Priority is a general recommendation. For a niche, the niche directory
  can be worth more than a general platform.
- The list does not measure which directories each AI cites. That changes
  by question, city and date, and should be measured for your case.

## Method

A directory enters the list only if all of this is true:

1. **It shows the business name and at least the phone or the address** on
   a page of its own, or it is an official professional register.
2. **It serves businesses in Brazil**, or in the US for the US section.
3. **It answered when checked**, or only blocked the bot and opens in a
   browser.
4. **It has an audience or a function of its own**: people use it to find
   businesses, it feeds data to other services or it confirms a
   professional registration.

The starting sources were Whitespark's citation list for Brazil, research
by niche and two lists sent by the author, one for Brazil and one for the
US. Each URL was opened by script on 2026-12-17, following redirects, to
check that it answers and where it leads. That is how the research found,
for example, TeleListas redirecting to Buscja, DogHero to Petlove and
TheFork Brazil to Portugal.

Last check: 2026-12-17.

## File formats

| File | What it holds |
|---|---|
| [`data/diretorios.json`](data/diretorios.json) | Single source of the list: categories, directories and sites left out, with notes in Portuguese, English and Spanish |
| [`data/diretorios.csv`](data/diretorios.csv) | The same directories as CSV, generated from the JSON, for spreadsheets |
| [`scripts/build.py`](scripts/build.py) | Validates the JSON and generates the CSV and the tables of the three READMEs. Python standard library only |

To change the list, edit the JSON and run:

```
python scripts/build.py
```

GitHub Actions runs `python scripts/build.py --check` on every push and
pull request, and fails if the CSV or the READMEs are out of date.

## Learn more

These pages are written in Brazilian Portuguese.

- [O que é SEO local](https://lucasferrazseo.com/glossario/seo-local/) (glossary entry, Lucas Ferraz SEO): what local SEO is and how it differs from traditional SEO.
- [NAP no SEO local](https://lucasferrazseo.com/glossario/nap/) (glossary entry, Lucas Ferraz SEO): what NAP is and what Google checks in Maps.
- [O que é o Google Perfil da Empresa](https://lucasferrazseo.com/glossario/google-perfil-da-empresa/) (glossary entry, Lucas Ferraz SEO): what Google Business Profile is and what has changed.
- [O que é GEO (Generative Engine Optimization)?](https://lucasferrazseo.com/glossario/geo/) (glossary entry, Lucas Ferraz SEO): what GEO is, how it differs from SEO and how citation by AI is measured.

## Related repositories

Other open source repositories by the same author:

- [schema-org-templates-br](https://github.com/LucasFerrazSEO/schema-org-templates-br): JSON-LD templates for Brazilian businesses, with Brazilian address and phone formats.
- [Google-Taxonomies-EN-PT-ES](https://github.com/LucasFerrazSEO/Google-Taxonomies-EN-PT-ES): Google Business Profile categories in English, Portuguese and Spanish.
- [entity-sameas-check](https://github.com/LucasFerrazSEO/entity-sameas-check): audits the `sameAs` profiles in the organization's JSON-LD.
- [geo-measurement-protocol](https://github.com/LucasFerrazSEO/geo-measurement-protocol): open protocol to measure brand citation by AI.
- [citation-round-logger](https://github.com/LucasFerrazSEO/citation-round-logger): logs AI citation rounds and calculates share of voice.
- [website-seo-geo-checklists](https://github.com/LucasFerrazSEO/website-seo-geo-checklists): 20 verifiable checklists for building and running websites, each item linked to primary documentation.

## Contributing

Directory suggestions, pricing or URL fixes and reports of sites that went
offline are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) for the
criteria and the format of a suggestion.

## Author

[Lucas Ferraz](https://lucasferraz.com) is an SEO, website development and Generative Engine Optimization specialist and the founder of [Lucas Ferraz SEO](https://lucasferrazseo.com). ORCID: [0009-0004-1265-7226](https://orcid.org/0009-0004-1265-7226).

## License

The list content (tables, notes, CSV and JSON) is licensed under
[Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/),
see [LICENSE](LICENSE). The script is under the MIT license, see
[LICENSE-CODE](LICENSE-CODE). Every directory listed is a third-party
service with its own terms.
