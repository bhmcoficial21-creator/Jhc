# Kit de Produção: Canção de Acalanta

> O que entra no produto, de onde vem cada coisa, quanto custa e em que ordem fazer.
> Regra de ouro: **tudo que dá para fazer em código é feito em código (grátis)**. Ferramenta paga só para voz cantada, narração e a imagem do panda. Todos os prompts já estão prontos em `PROMPTS.md`: é só copiar, colar e gerar **uma vez**.

---

## 1. O produto final (versão 1)

### ☀️ Brincar (dia)
| Conteúdo | O que é | Diferencial | Como fazemos | Custo |
|---|---|---|---|---|
| **Cartões de alto contraste** | 36 cartões em 3 fases (0–3, 3–6, 6–12 meses), para imprimir e para ver no app | Cada cartão tem uma **canção combinando** | Gerados em código (SVG → PDF) | Grátis ✅ |
| **Tummy time com música** | 3 sessões (1, 2 e 3 min): a música dura exatamente o tempo do exercício | Ninguém tem. Tira o estresse do bebê de bruços | 3 músicas no Suno + timer no app | Suno |
| **Massagem cantada** | Cada estrofe é um movimento ("nas perninhas… na barriguinha…") | **Ninguém faz** | 1 música no Suno + ilustrações do panda fazendo os movimentos | Suno + imagem |
| **Dança do Panda Lalá** (2+ anos) | 3 desenhos de movimento que **desligam sozinhos** em 15 min | O oposto do YouTube | Animação em código + 3 músicas no Suno | Suno |

### 💛 Acalmar (crise)
| Conteúdo | Status |
|---|---|
| **Botão SOS Choro** (5 passos com som) | ✅ pronto no app |
| **Narração do SOS** (voz calma guiando os passos) | Roteiro pronto → ElevenLabs |
| **Respira, mãe/pai** (2 min) | ✅ pronto, falta a narração (roteiro pronto) |

### 🌙 Dormir (noite)
| Conteúdo | Status |
|---|---|
| **10 sons** (shhh, ruído branco/rosa/marrom, útero, coração, chuva, mar, secador, ventilador) | ✅ prontos, gerados em código |
| **4 canções instrumentais** em caixinha de música | ✅ prontas em código |
| **8 canções cantadas originais** | Letras prontas → Suno |
| **Cante você**: a letra na tela para os pais cantarem | Código (usa as letras do `PROMPTS.md`) |
| **Modo Noite + timer que abaixa devagar** | ✅ pronto |

### 🎁 Extras que vendem
| Extra | Como fazemos |
|---|---|
| **Canção com o nome do bebê** (order bump) | Suno: 1 música-modelo com espaço para o nome (ver a seção 4) |
| **Mascote: Panda Lalá** | Imagem realista (prompt pronto) |

---

## 2. Onde conseguir cada coisa (e a licença)

| O quê | Ferramenta / fonte | Licença para vender | Preço aproximado (conferir no site) |
|---|---|---|---|
| **Canções cantadas e músicas** | **Suno Pro ou Premier** | Uso comercial **só no plano pago** e só nos downloads dentro da cota mensal (**Pro: 20/mês, Premier: 60/mês**). Música feita no plano grátis **não** vira comercial depois. Os direitos continuam valendo depois de cancelar | Pro ~US$ 10/mês · Premier ~US$ 30/mês |
| Alternativa para música | **ElevenLabs Music** (Eleven Music) | Planos pagos permitem uso comercial online. Cinema, TV e rádio têm regras próprias, então conferir a tabela do seu plano | Starter ~US$ 6/mês |
| **Narração falada** (SOS, Respira, instruções) | **ElevenLabs** (voz) | Plano pago: uso comercial | Starter ~US$ 6/mês |
| **Imagem realista do panda** | ChatGPT (imagem), Midjourney, Leonardo, ou o **vidIQ conectado aqui** (precisa de 12 créditos por imagem; a conta tem 3) | Plano pago de cada ferramenta | Variável |
| **Efeitos sonoros** (chocalho, caixinha de música, plim) | **Freesound** (usar só os marcados **CC0**), BigSoundBank (CC0), Pixabay | CC0 = livre, sem crédito. **Conferir a licença em cada arquivo** | Grátis |
| **Trilhas prontas** (se precisar) | **Pixabay Music** | Uso comercial permitido **dentro de um app** (não pode vender a música sozinha) | Grátis |
| **Animações de ícones/botões** | **LottieFiles** (animações gratuitas públicas) | Lottie Simple License: uso comercial em apps (conferir a página de cada animação) | Grátis |
| **Ideias de botões** | **Uiverse.io** (código aberto, MIT segundo o repositório) · Awwwards e Dribbble (só inspiração) | MIT: pode usar e modificar | Grátis |
| **Melodias tradicionais** (Nana Neném, Boi da Cara Preta, Brahms, Brilha Brilha) | Domínio público: **regravamos do zero** | Melodia livre. **Nunca** baixar gravações prontas do YouTube | Grátis |
| **Vídeos de animação com IA** (opcional) | Runway (pago, uso comercial). Kling e Veo têm regras confusas, então evitar | Plano pago | Caro, então **preferir animação em código** |
| Música infinita via API (versão futura) | Mubert API (tem página para apps de sono de bebê) | Licença comercial nos planos pagos | Sob consulta |

> ⚠️ **Não usar:** gravações do YouTube, músicas de canais infantis (Galinha Pintadinha, Bita etc.), personagens de outras marcas, nem imagens de sites como Bambuk Studio.

---

## 3. Orçamento mínimo para lançar

| Item | Plano | Custo |
|---|---|---|
| Suno Premier (1 mês) | 60 downloads comerciais: as 8 canções + 3 tummy time + 1 massagem + 3 de dança + 1 modelo do nome = **16 faixas**, e sobram ~44 para canções com nome | ~US$ 30 |
| ElevenLabs Starter (1 mês) | Narrações (cerca de 6 minutos de áudio) | ~US$ 6 |
| Imagem do panda | Plano que você já tem (ChatGPT/Midjourney) ou ~24 créditos no vidIQ | US$ 0–10 |
| **Total** | | **~US$ 36–46 (cerca de R$ 200–250)** |

Todo o resto (app, sons, caixinha de música, animações, cartões, botões, página de vendas) é código e já está pronto ou fica pronto sem custo.

---

## 4. ⚠️ Atenção com a "Canção com o nome do bebê"

O Suno libera só **20 (Pro) ou 60 (Premier) downloads comerciais por mês**. Se cada cliente gerar uma canção nova, a cota acaba rápido.

**Estratégia recomendada:**
1. **Antes de lançar**, gerar a canção com os **40 nomes mais registrados no Brasil** (lista no `PROMPTS.md`). Isso cobre boa parte dos pedidos com entrega imediata.
2. Nomes fora da lista entram na fila e são entregues **em até 48 horas**.
3. Se as vendas passarem de ~60 nomes novos por mês, migrar para o ElevenLabs Music ou contratar uma cantora para gravar os nomes como "inserts" (só o trecho do nome, encaixado na faixa).

---

## 5. Ordem de execução (sem desperdício)

| # | Tarefa | Quem | Tempo |
|---|---|---|---|
| 1 | Assinar o Suno Premier e o ElevenLabs Starter | Você | 10 min |
| 2 | Gerar as 16 faixas com os prompts do `PROMPTS.md`, **2 variações cada**, escolher a melhor e baixar só a escolhida (não gaste download nas outras) | Você | 2 h |
| 3 | Gerar as narrações (roteiros prontos) | Você | 30 min |
| 4 | Gerar a imagem do Panda Lalá (prompt pronto) e as 4 poses | Você | 30 min |
| 5 | Me mandar os arquivos (MP3 + PNG) | Você | 5 min |
| 6 | Colocar tudo no app, nos cartões, no "Cante você" e no timer do tummy time | Eu | 3–4 h |
| 7 | Gerar as canções com os 40 nomes | Você | 1–2 h |

**Formato dos arquivos para me mandar:**
- Músicas: MP3 de 192 kbps ou mais, com nomes iguais aos do `PROMPTS.md` (ex.: `03-lua-de-algodao.mp3`)
- Narrações: MP3, um arquivo por passo (ex.: `sos-passo-1.mp3`)
- Panda: PNG com fundo transparente, pelo menos 1500 px

---

## Fontes
- Suno: [Que direitos tenho no plano pago?](https://help.suno.com/en/articles/9601665) · [FAQ das mudanças (downloads e termos)](https://help.suno.com/en/articles/13614785) · [O que é uso comercial](https://help.suno.com/en/articles/9601985)
- ElevenLabs: [Termos do Eleven Music](https://elevenlabs.io/eleven-music-model-specific-terms) · [Termos v1](https://elevenlabs.io/eleven-music-v1-terms)
- Pixabay: [FAQ](https://pixabay.com/service/faq/) · [Resumo da licença](https://pixabay.com/pt/service/license)
- LottieFiles: [Licenciamento](https://help.lottiefiles.com/animation-licensing-basics-) · [Uso comercial](https://help.lottiefiles.com/commercial-use-guide)
- Uiverse: [Repositório Galaxy](https://www.github.com/uiverse-io/galaxy)
- Efeitos: [BigSoundBank: caixinha de música (CC0)](https://bigsoundbank.com/plush-music-box-2-s0416.html) · [Freesound](https://freesound.org/s/72651/)
- Mubert: [Música por IA para apps de sono de bebê](https://mubert.com/pt/api/use-cases/ai-music-for-baby-sleep-apps) · [Licença](https://mubert.com/render/license)
- Vídeo com IA: [Licenciamento de vídeo com IA em 2026](https://licenseorg.com/blog/ai-video-licensing-2026)
