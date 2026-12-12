# Google Ads: armadilhas de execução e da verificação

Referência da `/executora-ai-chrome`. Ler quando o runbook for de Google Ads (ou de rastreamento que crie ou edite ação de conversão do Google Ads). Campanha de vídeo/Demand Gen: ler também `google-ads-demand-gen.md`. Entram no runbook só as armadilhas que se aplicam, com o texto já pronto para o agente.

## RSA: Eficácia do anúncio. Médio e Ruim não podem existir

Regra da operação, depois de um RSA sair em `POOR`: nenhum RSA fica em Médio ou Ruim. Nunca. **Alvo Excelente, piso Bom.** Eficácia do anúncio entra direto no Ad Rank (origem: conta perdendo 66% de impressão por classificação, e RSA salvo em "Médio" é entregar o bloco sem entregar o resultado).

É a **única parte do runbook em que o agente tem mandato explícito para reescrever conteúdo**, e a instrução vai escrita com todas as letras:
- Depois de colar os 15 títulos e as 4 descrições, **ler o medidor de Eficácia do anúncio**.
- **Excelente:** salvar e seguir.
- **Bom:** tentar chegar em Excelente ajustando o que o painel apontar. Não conseguindo, **salvar em Bom** e registrar o que tentou.
- **Médio ou Ruim:** **não salvar assim.** Ajustar até subir, pelas boas práticas: títulos com 24 a 30 caracteres, nenhuma palavra repetida entre títulos, pelo menos 3 títulos com a palavra-chave principal do grupo, descrições que não repetem os títulos, e **no máximo 1 fixação, na Posição 1**.
- **COMECE SEM NENHUMA FIXAÇÃO.** O padrão antigo de fixar o título 1 na Posição 1 derrubou a Eficácia para Médio, e para Ruim depois de salvar; o agente tirou o alfinete e a nota subiu para Bom. Fixar trava a combinação que o Google usa para calcular a nota. **Padrão: ZERO alfinete.** Fixação só com motivo escrito (obrigação jurídica, nome de marca que não pode aparecer fora da posição 1) e **nunca mais de uma**.
- **Nunca aceitar as sugestões automáticas do painel** para subir a nota: são recomendação da plataforma (trava 3). O ajuste é do agente, pelas regras acima.
- **A nota que vale é a da LISTA, não a do editor** (o editor mostra previsão em tempo real; a lista, o valor que o Google calculou. Caso: editor "Bom", lista "Ruim", API `POOR`). Texto para o runbook:
  > Depois de salvar o anúncio, **volte para a lista de anúncios do grupo e recarregue a página (F5)**. A nota que vale é a da **lista**, não a do editor. Se a lista mostrar **Médio** ou **Ruim**, reabra o anúncio e corrija, mesmo que o editor estivesse mostrando Bom. **Registre as duas notas no relatório: a do editor e a da lista.**

**Desempates escritos, para ele não escolher sozinho:**
- **Palavra-chave × 24 caracteres mínimos:** quando o Google cobrar palavra-chave ausente no título e ela não couber nos 24 caracteres mínimos, **a palavra-chave ganha** (relevância é componente de Ad Rank; comprimento mínimo é régua nossa). Caso: três títulos ficaram com 21 caracteres, o agente estava certo e a nota subiu.
- **Palavra-chave × diversidade** (caso: 6 dos 15 títulos começaram com a mesma palavra, em pares como `Armário Filtrado Sem Dutos` / `Armário Filtrado p/ Reagentes`):
  > A palavra-chave principal pode aparecer em **até 4 títulos**, mas **no máximo 3 títulos podem COMEÇAR com a mesma palavra**. E **nenhum par de títulos pode compartilhar 2 palavras seguidas** (`Armário Filtrado` em dois títulos é proibido). Quando as duas regras colidirem, **a diversidade ganha**: a relevância já está garantida por 3 ocorrências da keyword, e a 4ª não paga o custo de perder variedade.

**Sobressalentes obrigatórios:** todo bloco de RSA entrega **15 títulos + no mínimo 5 sobressalentes** e **4 descrições + 2 sobressalentes**, já validados no limite de caractere, com os sobressalentes **deliberadamente diferentes entre si no começo da frase**, para ele substituir sem inventar promessa que o cliente não cumpre. Sem reserva, o runbook de RSA não sai. (Caso: 15 títulos exatos e nenhuma reserva; obrigado a trocar, o agente criou variações da mesma palavra. O defeito foi do runbook.)

**Teste antes de entregar** (10 linhas de script sobre a lista): quantos títulos começam com a mesma palavra → **máximo 3**; pares com 2 palavras seguidas iguais → **zero**; comprimento → títulos ≤ 30, descrições ≤ 90.

**No relatório:** "Eficácia no editor / Eficácia na lista após F5", por anúncio, e o que foi trocado para chegar nela.

## Correspondência, keywords e negativas

- **A correspondência se define pela pontuação que ele cola:** colchete = exata, aspas = frase, sem nada = ampla. Continue escrevendo assim, porque funciona em qualquer versão da interface. **Existe** seletor em `Editar → Alterar tipos de correspondência`: **não escreva que o seletor não existe** (ele vê o botão e desconfia do runbook inteiro).
- Por isso, **listas de correspondência diferente podem entrar num salvamento só.** Quebre o bloco só se a contagem esperada for diferente.
- **O seletor de correspondência fica POR LINHA, a um clique, e sugere ampla.** Caso: um clique fora de alvo numa página rolada abriu o seletor de uma linha em exata com **"Correspondência ampla · Recomendado" no topo**; nada foi escolhido e o F5 confirmou exata. **Em conta sem ampla, o runbook avisa disso e manda reconferir a coluna "Tipo de corresp." depois de qualquer clique acidental.**
- **Keyword com o mesmo texto em vários tipos de correspondência:** a tabela do grupo pagina de 10 em 10. Use o filtro "Texto da palavra-chave contém …" e pause pelo ponto de status da linha **certa** (correspondência + status "Qualificada"). O filtro fica salvo na tela: avise ou remova ao terminar.
- **O filtro de status da tela de keywords NÃO tem "Pausada"** (só "Todas", "Ativadas" e "ativadas, pausadas"). Não peça contagem de pausadas direto: total com "ativadas, pausadas" menos ativas com "Ativadas".
- **Dois status de keyword nova, que NÃO são a mesma coisa** (o runbook separa os dois; juntar como "atraso de tela" ensina o agente a ignorar informação verdadeira):
  - **"Pendente · Em análise"** é atraso de tela. **Não espere, não recrie**: a API já a mostra aprovada. Só registrar.
  - **"Não qualificada · Baixo volume de pesquisas"** é **classificação real do Google**: aprovada, mas não veicula enquanto o volume não aparecer. **Registrar como achado**, não como falha, e **não pausar** (não gasta, não atrapalha, e pausar só remove a chance de ela voltar).
- Keyword marcada como pouco veiculada **não se pausa** se o runbook não mandar.
- Negativa de **campanha** e de **grupo** são abas diferentes; o runbook diz qual. (Caso: oito negativas aplicadas no grupo em vez da campanha, corretamente naquele caso, fizeram a verificação de campanha acusar zero.)
- **Contagem de negativa não se lê na tela sem filtrar o nível.** Não há seletor de nível; há uma **coluna "Nível"**, e o rodapé soma negativa de campanha, de grupo **e uma linha por lista compartilhada vinculada**. O pré-voo manda **filtrar a coluna Nível em "Campanha" e descontar as linhas de lista**, ou não pede contagem de negativa na tela. (Caso: esperado 442, tela 523 = `442 de campanha + 79 de grupo + 2 linhas de lista`.)
- **Remoção em lote, não item por item:** conferir que a seleção tem exatamente os N itens da lista e remover de uma vez. A segurança está na conferência da seleção, não no número de cliques.
- **Nome de menu muda:** *"Listas de palavras-chave negativas"* virou **"Listas de exclusão"**.

## URLs e caminhos

- **URLs que dão 404:** `/aw/negativekeywordlists`, `/aw/sharedlibrary`, `/aw/campaigns/settings`, `/aw/assets`, `/aw/negativekeywords`. **Não mande abrir por URL inventada.**
- **Caminhos que funcionam:** negativas de campanha em `/aw/keywords?campaignId=…` (com os parâmetros da sessão) › aba "Palavras-chave negativas" (`/aw/keywords/negative`); a tela de keywords guarda filtro antigo ("Keyword text contém …"): remover antes de contar. Listas de negativas por Ferramentas › Biblioteca compartilhada › Listas de exclusão (cai em `/aw/negativekeywordlist`). Faturamento em `/aw/billing/summary`. Keywords de um grupo em `/aw/keywords?campaignId=…&adGroupId=…`. Metas em `/aw/conversions`. Configurações da campanha pelo botão **"Configurações"** no topo da Visão geral (`/aw/overview?campaignId=…`), que abre painel lateral.
- Orçamento se digita em reais, com vírgula.

## Conversões e metas

- **Primária/secundária NÃO se troca no Resumo das metas** (a coluna "Otimização de ações" não é clicável e o ⋮ só oferece "Mudar para outra meta" e "Remover"). Caminho: nome da ação › aba **Configurações** › **Otimização de ações** › "Ação primária…" › Salvar.
- **Ação criada pelo Google não se rebaixa de primária para secundária. Não escreva esse bloco.** Antes de escrever bloco de primária/secundária, filtrar por `conversion_action.origin`: só origem `WEBSITE` (sua, via tag/GTM) é editável. Origem `GOOGLE_HOSTED`, `CALL_FROM_ADS` ou `STORE` (caso: `Clicks to call`, 3 de `Local actions`, 4 de `Smart campaign`, `Store visits`) mostra o seletor Principal/Secundária cinza; a única saída da tela é remover a ação. O agente cancelou sem salvar, certo: o runbook proibia remover.
- **E não tire a meta "Contatos" do padrão da conta:** a categoria `CONTACT` mistura as ações lixo com as que importam (no caso, a de formulário e a de WhatsApp); tirar a meta cegaria o lance automático (inclusive tCPA). O risco real ("campanha nova herda o conjunto de metas da conta") se resolve **no nível da campanha**: ao criar campanha, definir as metas dela explicitamente.
- **Meta de conversão da campanha:** painel Configurações › Metas de conversão › "Alterar as metas da campanha" › marcar as caixas › **Salvar do diálogo e depois o Salvar da seção** (dois saves; só o primeiro não grava). Confirmação: a frase do topo vira "otimizada para gerar Contatos, Enviar formulários de lead".
- **"Não usar valor para esta ação de conversão" NÃO EXISTE MAIS.** Não escreva. Padrão: **"Usar o mesmo valor para todas, R$ 1"** (o que a API mostra nas ações antigas: `default_value: 1`, `always_use_default_value: true`); em efeito é só contar conversão. Contraste proposital: no GA4 o padrão é "Não definir um valor" (ver `gtm-rastreamento.md`).
- **O assistente de conversão vem com "Chamadas telefônicas" PRÉ-MARCADA:** o runbook manda desmarcar, senão nasce uma ação de chamada que ninguém pediu.

## Públicos

- **Nome de público aparece TRADUZIDO no editor e igual ao original na tabela de vínculos:** `All Converters` = **"Todos os usuários que fizeram uma conversão"**; `Todos os visitantes (AdWords)` = **"Todos os visitantes (Google Ads)"**. O runbook traz os dois nomes, ou ele marca `Todos os visitantes (Google Analytics)`, que é outra lista. Depois de salvar, a tabela volta ao nome do runbook: é por ali que se confirma.
- **Caminho dos públicos:** `Procurar → "Como eles interagiram com sua empresa (Segmentos dos seus dados)"`. Combinação personalizada e visitantes de site ficam em sub-seções diferentes. Em campanha já editada, aparecem em **"Recentes"** na aba Pesquisa.
- **A lista de clientes não aparece na busca livre:** caminho `Procurar → Listas de clientes`.
- **"Observação (recomendado)" já vem marcado** e "Segmentação" desmarcado. Continue mandando conferir; não é armadilha de alto risco.

## Ativos

- **Cabeçalho de snippet não se troca sozinho:** o cabeçalho governa os valores (trocar "Tipos" para "Marcas" mantendo tipos de produto é pedido de reprovação). Troca de cabeçalho só entra com os valores novos de cada cabeçalho.
- **Edição de link de site abre escolha de ESCOPO, e o runbook decide por ele.** Caso: a tela ofereceu o link na conta, 11 campanhas e 45 grupos; o runbook só falava de conta, ele aplicou só na conta e registrou (as 12 vinculações do texto antigo eram 10 em campanhas REMOVIDAS e 2 em PAUSADAS: sorte da conta, não da instrução). **Todo bloco de edição de ativo compartilhado declara o escopo** ("aplique SOMENTE no nível de conta; recuse a propagação para campanhas e grupos"), com o motivo.
- **NOME DA EMPRESA tem que corresponder ao ANUNCIANTE VERIFICADO, senão nasce reprovado.** Caso: o nome fantasia na campanha de Marca, reutilizando o ativo de nome da empresa das outras campanhas, deixou **as 3 campanhas `NOT_ELIGIBLE` com `ASSET_DISAPPROVED`** (duas já estavam assim havia meses). O anunciante verificado era a razão social. **Antes de escrever o bloco, ler `campaign_asset.primary_status` e `primary_status_reasons` dos existentes**; se estão reprovados, o item é atualizar a verificação do anunciante com o nome fantasia (pedido ao cliente, não bloco). **Reutilizar ativo reprovado propaga a reprovação na hora**, sem análise nova.

## Recomendações

O painel de **Recomendações** não se toca, **exceto para DESCARTAR** quando o runbook mandar. O botão **não se chama "Descartar"**: era **"Dispensar tudo"**, no menu de 3 pontos de cada card. Escreva os dois nomes.

## Faturamento

- Limite de gastos da conta fica em **Faturamento**, não em orçamento de campanha.
- **CONTA PRÉ-PAGA NÃO TEM "LIMITE DE GASTOS".** Em pré-paga o `account_budget` existe, mas `approved_spending_limit_micros` é a **soma dos depósitos**, e `aprovado − servido + total_adjustments` é o **saldo disponível** da tela. Caso: R$ 4.125,00 aprovados × R$ 4.123,24 servidos; o runbook dizia "limite vitalício" e que recarregar não resolveria; a tela dizia pré-paga, fundos R$ 2,44, recarga automática desativada (`1,76 + 0,68 de ajustes = 2,44`). O pedido certo era recarregar. **Antes de escrever "elevar o limite", confirme o tipo de cobrança**; se o agente disser que o campo não existe na tela, **ele está certo e o runbook está errado**.

## Renda familiar e idade

- **Em Demand Gen, excluir idade pela tabela** (Públicos-alvo › Informações demográficas › Idade › selecionar linha › Editar › Excluir) **FALHA** com "1 faixa etária não foi excluída" (relatório de ações em massa: 0 alterações). **Funciona dentro do público:** grupo › Público-alvo › lápis › Informações demográficas › Idade (seletores mín/máx) e › **Informações demográficas adicionais › Renda familiar** (seletores "10% com maior renda" a "30%"; **desmarcar a caixa Desconhecida** aqui e na Idade). Salvar no painel; a tela mostra "As mudanças foram aplicadas".
- **Search:** Públicos-alvo › Informações demográficas › aba **Renda familiar** (`/aw/demographics/income`; idade é `/aw/demographics`; `/aw/demographics/age` dá 404). A tabela lista **faixa × grupo** (7 faixas × N grupos). Selecionar e Editar › Excluir do grupo de anúncios.
- **Seleção em tabela grande desalinha:** a barra azul "Você selecionou N" empurra a tabela e cliques por coordenada caem na linha errada. **Técnica segura:** com a barra já aberta, marcar TODAS pelo checkbox do cabeçalho e **desmarcar** as faixas que ficam, conferindo o contador antes de Editar (ex.: 6 grupos, alvo 10-30% sem Desconhecida: 42 linhas − 18 que ficam = 24 a excluir; "Você selecionou 18"). Linhas já excluídas seguem na tabela (status vermelho "Excluído do grupo de anúncios").
- **Padrão de renda:** excluir "50% inferiores" (na tela, **"50% com menor renda"**) e **"Desconhecida"** em cada grupo, deixando as outras 5 faixas ativas. Por grupo são 2 exclusões; com 3 grupos, "Você selecionou 6". Uma régua mais fechada (por exemplo, só 10-30%) é regra de cliente específico, não o padrão.
- Verificação: `ad_group_criterion` com `type = 'INCOME_RANGE'` e `negative = TRUE` (Search) ou `audience.dimensions` → `household_income.income_ranges` (Demand Gen; 510004-510006 = top 30%; sem `include_undetermined` = Desconhecida fora). A tela de Demand Gen segue mostrando as faixas excluídas como "Qualificada": **a API é a prova**.

## Login do navegador

Se o navegador tem mais de um login Google (pessoal, de agência, de cliente), o `authuser` da URL pode abrir a conta errada. Abra `ads.google.com/nav/selectaccount` **sem authuser** depois que o login certo estiver ativo, e confirme o e-mail no canto antes de qualquer clique.

## Armadilhas da minha verificação (Google Ads)

- **Editar título de RSA no lugar NEM SEMPRE muda o ID do anúncio** (já mudou e já manteve o ID com 3 títulos trocados). Escrever *"o ID pode mudar; registre o ID antes e depois"* e **não acusar divergência pelo ID igual**.
- **`ad_group_ad.ad_strength` muda sozinho.** Caso: `EXCELLENT` às 15h, `GOOD` às 18h, mas o pré-voo já lia "Bom" às 17h47, antes de qualquer alteração (recálculo do Google). **Não atribua mudança de força a um bloco sem a leitura imediatamente anterior.**
- **`ad_group_ad.ad_strength` volta `PENDING` logo depois da criação** (a tela já mostra "Bom"/"Excelente"): não é divergência; reconferir em 24h e registrar como não verificado no fechamento. Já **`POOR` ou `AVERAGE` não é defasagem**: conferir o conteúdo antes de descartar como atraso (contar repetição de primeira palavra responde na hora).
- **`pinned_field` prova fixação:** vazio em todos os títulos = zero alfinete.
- **Caminho de exibição não é URL:** `path1`/`path2` são texto cosmético; a página real é `final_urls`.
- **O recurso `recommendation` devolve MENOS que a tela** (caso: API **6**, tela **13**; faltavam IA Max, imagens em anúncios, segmentos por lista de clientes, palavras-chave redundantes, gateway de tag, logo da empresa). Não trate a contagem da tela como divergência de pré-voo: peça a lista de nomes, não o número. Recomendação "Ative a IA Max" não aplicada se confere por `network_settings` (busca, display e parceiros de pesquisa em `false`).
- **Orçamento reportado se confere em `campaign_budget.amount_micros`.**
- **`conversion_action.tag_snippets` devolve o rótulo** no `send_to` (`AW-<id>/<rótulo>`): confere o rótulo reportado sem print.
- **Editar texto de link de site NÃO altera o ativo: o Google cria um ATIVO NOVO, com ID novo, e revincula;** o antigo segue com o texto antigo. Caso: consultar `asset` com `asset.type = 'SITELINK'` e `limit 60` mostrou o antigo com o texto velho, e o bloco quase foi reportado como não executado; a consulta truncou em 60 e o novo nasceu com ID alto. **Regra:** nunca listar com `limit` e olhar o ativo antigo; consultar `ORDER BY asset.id DESC LIMIT 12` (o novo é o primeiro) e conferir o vínculo em `customer_asset` / `campaign_asset`.
- **`campaign_criterion.device.bid_modifier` volta `0` tanto para dispositivo EXCLUÍDO (−100%) quanto para SEM AJUSTE.** Conferir na tela (Insights e relatórios › Quando e onde os anúncios foram veiculados › Dispositivos), que mostra −100% e "–".
