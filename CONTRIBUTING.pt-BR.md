[English](CONTRIBUTING.md) · **Português (Brasil)**

# Como contribuir

Obrigado por ajudar a manter esta lista correta. Sugestões de diretórios
novos, correções de preço ou de URL e avisos de site fora do ar são
bem-vindos pelas [Issues do GitHub](https://github.com/LucasFerrazSEO/diretorios-seo-local/issues)
ou por pull request.

## Critérios de inclusão

Um diretório entra na lista só se tudo isto for verdade:

1. Mostra o **nome da empresa e ao menos o telefone ou o endereço** numa
   página própria, ou é **registro oficial** de uma profissão.
2. **Atende empresas no Brasil**, ou nos EUA para a seção dos EUA.
3. **Responde** no navegador na data da sugestão.
4. Tem **audiência ou função própria**: é usado por quem busca empresa, é
   fonte de dados de outros serviços ou confirma um registro profissional.

Redes de páginas por cidade feitas em massa, sites de bookmarks, diretórios
de links e plataformas de publicação (Medium, Quora, Issuu e parecidas) não
entram.

## Como sugerir um diretório

Abra uma issue ou um pull request com:

- nome e URL da página de cadastro ou da home;
- categoria (uma das seções do README, ou uma nova com justificativa curta);
- modelo de cobrança como aparece no site (grátis, freemium, pago, comissão,
  só parceiros, oficial);
- tipo de cadastro (manual, reivindicar, automático, registro oficial,
  editorial);
- uma frase sobre para quem serve e o que o diferencia.

## Pull request

1. Edite só o `data/diretorios.json`. As tabelas dos READMEs e o CSV são
   gerados.
2. Use um `id` novo em kebab-case. Ids existentes não mudam.
3. Escreva a observação nos três idiomas (`pt`, `en`, `es`), sem o caractere
   `|`.
4. Rode `python scripts/build.py` e inclua no commit os arquivos alterados.

## Regras para as observações

- Diga o que o diretório é e para quem serve. Não prometa posição, citação
  por IA nem resultado.
- Não inclua link de afiliado, de agência ou de consultor.
- Escreva com as suas palavras, sem copiar texto do site do diretório.

## Correções

Se um site saiu do ar, mudou de domínio ou passou a cobrar, abra uma issue
com o link que mostra isso. Diretórios que deixam de atender aos critérios
vão para a lista de avaliados e deixados de fora na revisão seguinte.
