# Meta Ads: armadilhas de execução e da verificação

Referência da `/executora-ai-chrome`. Ler quando o runbook for de Meta Ads. Entram no runbook só as que se aplicam, com o texto pronto para o agente.

## Publicação e status

- Entidade criada pode nascer como **rascunho**. **Publicar é um passo separado**: sem ele nada sai no ar. Depois de publicar, reabra e confirme que saiu de rascunho.
- Edição de público pode **pausar o conjunto sem avisar**: ao fim do bloco, confirme que está ativo nos três níveis.
- **Publicar leva o anúncio a "Em processamento" → "Em análise" → "Ativo"** (9 minutos num caso). Em análise, **conjunto e campanha mostram "Em análise", "Anúncios inativos" ou "Nenhum anúncio"**: herança visual do único anúncio, não parada; os botões de ligar/desligar seguem ligados. Escreva isso no bloco de reconferência para ele não tentar "religar".

## Portfólio comercial

**Portfólio na URL é o de ACESSO, não o do dono.** Caso: a URL trouxe o `business_id` do portfólio da agência, pelo qual o usuário entra, e o runbook trazia o do cliente, dono pela API; o agente seguiu pelo ID da conta, certo. **O runbook traz os dois**: dono (`ads_get_ad_accounts.business_name`) e o de acesso, e diz que a URL mostra o segundo.

## Modelo de mensagem do WhatsApp

- **A seção se chama "Conversas"**, com as abas "Modelo sugerido" / "Modelos salvos", não "Modelo de mensagem"; o diálogo do Editar também se chama "Conversas".
- **"Mensagem pronta" e "Perguntas frequentes" são opções de rádio excludentes**, não campos separados (um passo "não mexa na mensagem pré-preenchida" era impossível). O runbook escolhe uma e diz que a outra fica fora.
- **Marcar "Perguntas frequentes" cria 3 perguntas padrão** ("Onde você está?", "Você pode consultar o preço…", "Gostaria de fazer uma compra…"). Trocar o texto das 3 em vez de apagar e criar (foi o que o agente fez: certo e mais rápido).
- **Os botões são mensagens que o LEAD envia**, não perguntas do anunciante. Pergunta de qualificação vai na **Saudação**; os botões viram respostas prontas (por exemplo: "Quero saber os valores / Quero agendar uma visita"), com resposta automática opcional por botão.
- Quando a mudança deve ficar num anúncio só, o runbook manda **"Criar novo" modelo com nome próprio** em vez de editar o salvo: "Modelos salvos" é repositório da conta e a propagação para outros anúncios é **hipótese não confirmada** (não afirmar que acontece nem que não acontece).

## Armadilhas da minha verificação (Meta)

- **Passo obrigatório da conferência: listar TODOS os eventos do log de atividades na janela de execução, cruzar com as entidades nomeadas e perguntar à pessoa dona do login antes de atribuir.** Caso: o runbook nomeava só um anúncio; o log mostrou `Anúncio atualizado` nele **e em outros três anúncios de outra campanha, seis minutos depois**, mesmo usuário (Power Editor). A conclusão apressada foi que o modelo tinha propagado, e quase virou regra falsa: **era o gestor** editando à mão em paralelo. A leitura por `object_ids` das entidades do runbook teria dado "tudo bateu". O log pega tudo; quem fez, só a pessoa responde (o agente usa o login dela).
- **O conteúdo do modelo de mensagem não é legível por API** (`ads_get_creatives` não devolve saudação nem botões). Prova = print do diálogo + `creative_id` novo no anúncio + body/title/CTA iguais aos do criativo antigo.
- **Editar o modelo troca o `creative_id` (e o `video_id` em anúncio de vídeo) mantendo o ID do anúncio.** Não acusar troca de criativo por isso.
