# GTM, GA4 e rastreamento: armadilhas de execução e da verificação

Referência da `/executora-ai-chrome`. Ler quando o runbook mexer em GTM, GA4, tag ou LP. Se criar ou editar ação de conversão do Google Ads, ler também `google-ads.md` › Conversões e metas. Origem principal: um rastreamento de LP em 9 blocos, mais uma fase 2, em que os relatórios bateram 100% na API e no `gtm.js`, e os desvios do agente estavam certos.

## GTM

- **Salvar não é publicar.** O contêiner só vale depois de **Enviar → Publicar**; registre o número da versão publicada. (Caso: contêiner salvo e não publicado deixou a tag fora do ar com tudo parecendo certo na edição.)
- No acionador de clique, **não preencha a URL do clique na caixa de ativação**: desliga o acionador em silêncio. A condição de URL vai na condição de disparo.
- Use o **modo de visualização** para confirmar o disparo antes de publicar, quando o runbook pedir.
- LP nova em contêiner compartilhado precisa da linha dela na tabela de origem.
- **Tag do Google / configuração do GA4: acionador "Initialization - All Pages", não "All Pages"** (o GTM sugere sozinho e garante que a configuração carregue antes; o agente manteve o sugerido contra o runbook e estava certo).
- **Identificar tag de conversão do Google Ads pelo RÓTULO, não pelo nome** (o nome da tag era desconhecido; o rótulo de conversão achou de primeira).
- **Verificar quem mais usa o acionador ANTES de alterá-lo** (custa um minuto).

## GA4

- **Ao criar propriedade, o runbook diz SOB QUAL CONTA do Analytics criar.** Caso: a propriedade nasceu numa conta que podia ser login pessoal; propriedade órfã perde o histórico quando o login sai. **Padrão: uma conta de Analytics por cliente, igual ao GTM.** Verificar e mover quando nascer no lugar errado.
- **O menu não se chama mais "Conversões", e sim "Eventos-chave".** Escreva "Eventos-chave (em versões anteriores: Conversões)" e mande procurar o equivalente.
- **Ao marcar evento-chave, o GA4 já vem com valor padrão de US$ 1:** cria receita fantasma. **O runbook manda escolher "Não definir um valor" explicitamente.** Contraste proposital: no Google Ads o padrão é R$ 1 (a tela obriga escolher); no GA4 é "não definir".

## Relatório de rastreamento (campos a mais no Passo 4)

- Em contêiner compartilhado com site em produção: campo **"toquei em algo que JÁ EXISTIA no contêiner?"**.
- **Valores gerados** (rótulo, ID de medição, nº da versão) num bloco próprio no topo do relatório: são o insumo da verificação e da próxima rodada.

## Armadilhas da minha verificação (rastreamento)

- **Ler o contêiner publicado por `curl https://www.googletagmanager.com/gtm.js?id=<ID do contêiner>` substitui o print:** confirma ID de conversão, rótulo, ID de medição do GA4, nome do evento, parâmetros, valor padrão da tabela RegEx e os predicates de hostname e URL (no caso da fase 2: predicates 17 → 18, com o `_cn <domínio do cliente>` novo).
- **Contagem de tags: o `gtm.js` conta `__lcl` (listener de clique em link) como tag; a interface não.** O GTM injeta **1 `__lcl` por acionador de clique** (caso: interface 11, `gtm.js` 14, diferença = 3 acionadores de clique). **Fórmula: tags da interface = tags do `gtm.js` − nº de acionadores de clique.** O mesmo vale para `__html` e `__gclidw`, que a interface conta com outro nome.
- **Tabela de pesquisa de RegEx (`__remm`): conferir `vtp_fullMatch:false` e `vtp_ignoreCase:true` no `gtm.js`** (errados, a tabela nunca casa).
- **Variáveis: o cabeçalho da versão mostra as definidas pelo usuário; o detalhe mostra também as integradas** (8 × 20 no caso). Não é divergência.
- **`curl` em site com cache (WP Rocket, Cloudflare) pode devolver resposta PARCIAL.** Caso: a página de carrinho voltou com 18.682 bytes e zero ocorrência do ID do contêiner, e saiu o diagnóstico "carrinho sem GTM"; na releitura vieram 212.832 bytes com as 2 ocorrências. **Antes de afirmar que uma tag não está numa página, repita a leitura e compare o tamanho do corpo com o de uma página sabidamente OK.** Corpo muito menor = cache, não ausência.
