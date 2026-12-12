# Google Ads: Demand Gen e vídeo (YouTube)

Referência da `/executora-ai-chrome`. Ler junto com `google-ads.md` quando o runbook criar ou editar campanha de vídeo. Idade e renda em Demand Gen estão em `google-ads.md` › Renda familiar e idade.

## Antes de escrever runbook de vídeo: conferir a boa prática ATUAL da plataforma

- **Campanha de Vídeo Ação (TrueView for Action) NÃO EXISTE MAIS.** O Google bloqueou a criação em abr/2025 e migrou tudo para Demand Gen até abr/2026 (um plano antigo mandava criar Vídeo Ação; só apareceu revisando a boa prática atual na busca web). **Vídeo com objetivo de lead = Demand Gen.**
- **Demand Gen tem medidor de Eficácia, e o limite é FORMATO de vídeo, não texto.** "Bom" exige vídeo nos 3 formatos (16:9, 1:1, 9:16); "Excelente" exige 3 de cada. Só vertical para em **Médio** mesmo com 5 títulos, 5 títulos longos e 5 descrições. O runbook traz a exceção escrita: "se o único problema for formato, publique e registre". Peça as versões quadrada e horizontal ao designer **antes** da campanha.
- **Máximo de 5 vídeos por anúncio.** 6 vídeos = 2 anúncios (3+3) **no mesmo grupo** (um conjunto, vários anúncios: não fragmenta verba).

## A interface de Demand Gen (caminhos que funcionaram)

- Nova campanha → objetivo **Leads** → tipo **Geração de demanda**.
- **Metas que o vínculo de canal cria:** vincular o canal do YouTube cria `YouTube follow-on views` e `YouTube channel subscriptions` (`YOUTUBE_HOSTED`, principais) como **metas padrão da conta**; a campanha nova nasce com "Engajamentos" e "Visualizações resultantes no YouTube" ao lado do lead. **Remover as duas na tela de metas da campanha** (⋮ → Remover meta). No Search ficaram `biddable: false`, mas **toda campanha nova da conta nasce com elas** e precisa da remoção.
- **"Otimização de conversões de visualização" (BETA) vem MARCADA.** Desmarcar: conta lead de quem só viu o anúncio e infla o CPL.
- **Local e idioma ficam no GRUPO**, não na campanha. "Presença" já vem marcada.
- **Canais:** "Quero escolher" → só YouTube (In-stream, In-feed, Shorts). Desmarcar Discover, Gmail, Rede de Display e **Mapas** (opção nova).
- **Público:** no grupo, "Criar um público-alvo" abre painel único com Segmentos personalizados, Seus dados, Segmento semelhante, Interesses, Exclusões e Informações demográficas.
  - **Segmento personalizado aceita termos de busca E sites no mesmo segmento** ("Ampliar o segmento ao incluir também"). Não precisa criar dois.
  - **Idade:** seletor "18 a +65" → máximo **54** exclui 55–64 e 65+ (API: as duas `negative: true`).
- **Segmentação otimizada ignora a demografia, a menos que se marque** "Mostrar anúncios apenas para pessoas com a idade e o gênero que eu especificar". Sem isso, veto de idade do cliente não vale.
- **Segmento semelhante pode ser recusado** ("Não é possível exibir 1 segmento relacionado à lista de clientes devido a problemas de qualificação"): em conta nova a lista de clientes não serve de semente. **Escreva o caminho de contingência** (segue sem semelhante e registra).
- **Segmento de usuários do YouTube** (Gerenciador de públicos-alvo › + › Usuários do YouTube): **uma ação por segmento**; "Ver qualquer vídeo" é a mais ampla. Duração máxima 540 dias.
- **CTA "Simular" não existe.** Opções: Automatizado, Inscreva-se agora, Reservar agora, Compre já, Entre em contato, Doe agora, Download, Solicitar cotação, Peça agora, Saiba mais. Lead consultivo: **Saiba mais**.
- **Logo:** "Site ou rede social" e "Sugeridos" podem voltar vazios quando a LP está num domínio de terceiro (da agência, por exemplo). Tenha a logo **1:1, 1200×1200, fundo sólido** pronta. Logo retangular se padroniza com `sips` no Mac (resample + `-p 1200 1200 --padColor FFFFFF` + JPEG) ou ferramenta equivalente.
- **Campos de texto:** "+ Título" na primeira vez abre **vários campos**, e o cursor **não** vai para o novo; texto digitado cai no campo anterior. Clicar em cada campo antes de digitar.
- **Duplicar anúncio** copia texto, logo, URL e vídeos. Anúncio 2: renomear, adicionar os vídeos novos e só depois remover os antigos (a lista não pode ficar vazia).
- **Na REVISÃO, as "Otimizações de criativos" vêm TODAS ativadas:** vídeos mais curtos, redimensionados, prévia da LP, **texto gerado por IA** e sobreposição em vídeos. Desativar todas ("Gerenciar" → "Desativar todos"). Texto gerado é o risco maior: pode prometer prazo ou usar vocabulário que dispara reprovação de política (domínio já sinalizado como "jogo de azar", por exemplo).

## Armadilhas da minha verificação (Demand Gen)

- **Vínculo de canal do YouTube não aparece em `account_link` nem em `data_link`.** Prova: Central de dados › YouTube › Vinculado.
- **Anúncio recém-publicado volta `ad_strength: UNSPECIFIED` e `review_status: REVIEW_IN_PROGRESS`.** Atraso, não divergência; vale a nota do editor/lista na tela.
