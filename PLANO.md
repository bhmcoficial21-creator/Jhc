# Plano do low ticket: calma e sono do bebê

> Status: v2 (madrugada de 01→02/12/2026). Pesquisa concluída, app protótipo funcionando, página de vendas, copy e funil escritos. Veja **BOM-DIA.md**. Prazo para estar no ar: **03/12/2026**.
>
> **Feito:** tarefas 4 (sons gerados), 5 (copy), 6 (app), 7 (página), 8 (4 animações) e 13 (roteiros). **Falta:** 1, 2, 3, 9, 10, 11, 12 e as canções cantadas.
> Este arquivo é a fonte da verdade do projeto. As referências que chegarem (layout, botões, copy, funil, fotos) entram na pasta `referencias/`.

---

## 1. O problema que vamos resolver

Pais exaustos com um bebê que chora, grita, não pega no sono ou acorda toda hora. Na hora do desespero eles **não querem ler um e-book**. Querem apertar um botão e ter algo que funcione **agora**.

## 2. O que o mercado já oferece (pesquisa inicial)

| Quem | O que entrega | Onde falha |
|---|---|---|
| Infoprodutos de sono na Hotmart ("Método Soninho", "Sono do Bebê SOS", "Meu Bebê Consegue Dormir"...) | E-book ou curso: rotina, ciclo circadiano, métodos "sem deixar chorar" | É só leitura. Não ajuda às 3h da manhã, com o bebê chorando no colo |
| Hatch, SNOO/SNOObie | Aparelho físico com app, ruído branco, luz noturna | Caro (centenas de dólares) e em inglês |
| Huckleberry, Napper | App que registra o sono e prevê o horário da soneca | Planilha, não acalma ninguém. Assinatura em dólar |
| Storybook | Massagens guiadas, afirmações e meditações para criança dormir | Feito para crianças maiores e em inglês |
| YouTube (Hey Bear Sensory, Little Baby Bum) | Vídeos sensoriais e de alto contraste, coletâneas de canções de ninar | É de graça, mas tem anúncio no meio, nenhuma organização e muito estímulo de tela na hora de dormir |

**O que ninguém junta num lugar só:**
1. Um **botão de emergência** para a crise de choro, que diz o que fazer passo a passo e já toca o som certo.
2. **Canção de ninar com o nome do bebê.**
3. Um **modo noite sem tela**: só áudio e tela escura. É o que a pediatria recomenda e é o argumento que nos diferencia dos vídeos do YouTube.
4. **Cuidado com os pais**: um áudio de 2 minutos para a mãe ou o pai se acalmar antes, porque bebê sente o estado de quem está segurando.
5. Tudo **em português, sem anúncio e funcionando sem internet**.

## 3. O produto

### Nome (escolher 1)
- **Ninho Sonoro**
- **SOS Colinho**
- **Calmaria Baby**
- **Ninar Mágico**
- **Soninho em 1 Toque**

**Nome escolhido em 02/12: Canção de Acalanta** ("acalanta" vem do verbo acalantar). Falta conferir INPI (classes 9 e 41), domínio e @ no Instagram.

### O que a pessoa recebe: um web app (PWA) que se instala no celular como app
| Módulo | Conteúdo | Uso |
|---|---|---|
| **Botão SOS Choro** | 3 passos na tela (segurar, fazer shhh, balançar) com o som de "shhh" e ruído branco tocando automaticamente | Crise |
| **Sons que acalmam** | Ruído branco, ruído rosa, batimento do coração, útero, chuva, secador, shhh | Crise e sono |
| **Canções de ninar** | 10 a 15 faixas instrumentais e cantadas (melodias de domínio público regravadas + faixas próprias), com loop e timer | Sono |
| **Modo Noite** | Tela preta, só áudio, desliga sozinho no timer | Sono |
| **Desenhos calmos** | 5 a 8 animações lentas, pouco estímulo e cores suaves, para os momentos de calma **durante o dia** | Acalmar acordado |
| **Rotina do soninho** | Checklist curto por idade (0–3, 3–6, 6–12 meses) | Prevenção |
| **Respira, mãe/pai** | Áudio guiado de 2 minutos para quem está segurando o bebê | Os pais |

### Ofertas do funil
- **Produto principal:** R$ 19,90 a R$ 27,90 (testar o preço)
- **Order bump 1:** Canção com o nome do bebê, R$ 9,90 a R$ 14,90 (entrega em até 24h)
- **Order bump 2:** Pacote de desenhos extras + sons premium, R$ 9,90
- **Upsell:** Guia completo do sono por idade + acesso vitalício a novas músicas, R$ 37 a R$ 47
- **Downsell:** Versão só áudio, R$ 14,90

## 4. O funil

```
Anúncio (Reels/Stories: bebê chorando → parando)
   ↓
Página de vendas (1 dobra forte + prova + oferta)
   ↓
Checkout (Kiwify ou Hotmart) + order bumps
   ↓
Upsell → Downsell
   ↓
E-mail/WhatsApp com o acesso → App (PWA) → Onboarding em 30s
```

## 5. Plano de 48 horas

### Dia 1 (01/12): estrutura e conteúdo
| # | Tarefa | Quem |
|---|---|---|
| 1 | Você manda as referências (layout, botões, abertura, copy, funil, fotos) | Você |
| 2 | Fechar nome, paleta de cores e logo simples | Juntos |
| 3 | Escolher a plataforma de checkout (Kiwify ou Hotmart) e criar o produto | Você |
| 4 | Produzir os áudios: ruídos (gerados por código, sem custo de licença), canções de domínio público regravadas, áudio "Respira" | Eu gero / você aprova |
| 5 | Escrever a copy da página de vendas (headline, dores, mecanismo, oferta, garantia, FAQ) | Eu |
| 6 | Montar o app (PWA): tela inicial, SOS, sons, canções, modo noite, timer, offline | Eu |

### Dia 2 (02/12): página, funil e testes
| # | Tarefa | Quem |
|---|---|---|
| 7 | Montar a página de vendas no layout das referências | Eu |
| 8 | Animações calmas (versão inicial: 3 a 5) | Eu gero / você aprova |
| 9 | Liberar o acesso depois da compra (link protegido ou login simples com Supabase) | Eu |
| 10 | Publicar o app e a página (Hostinger), com domínio e HTTPS | Eu + você (domínio) |
| 11 | Pixel da Meta + eventos de compra | Você (conta) + eu (código) |
| 12 | Teste de ponta a ponta: anúncio → compra → acesso, no celular | Juntos |
| 13 | 3 criativos de anúncio | Eu roteirizo / você grava ou aprova |

### 03/12: no ar
Lançar com orçamento baixo, olhar CTR, CPC e conversão da página, e ajustar headline e preço.

## 6. Cuidados (para não ter problema com anúncio nem com a lei)
- **Nada de promessa médica.** Não escrever "cura cólica" nem "garantido dormir em 5 min". Usar "ajuda a acalmar" e "milhares de pais usam esse tipo de som".
- **Tela:** a Sociedade Brasileira de Pediatria e a AAP desaconselham tela para menores de 2 anos (exceto chamada de vídeo). Por isso o **sono é feito com áudio** e os desenhos ficam como "momento calmo do dia, com os pais junto". Isso vira argumento de venda, não fraqueza.
- **Música:** só melodias de domínio público regravadas ou faixas próprias/geradas com licença comercial. Nada tirado do YouTube.
- **Volume:** avisar que o ruído deve tocar baixo e longe do berço.
- **Garantia de 7 dias** (CDC + exigência das plataformas).
- Na copy, nenhuma marca de concorrente.

## 7. O que preciso de você agora
1. **Referências:** links e prints de páginas, botões, abertura, copy, funil e fotos que você gostou.
2. **Nome:** qual da lista, ou outro.
3. **Checkout:** Kiwify ou Hotmart?
4. **Domínio:** já tem algum? A Hostinger está conectada aqui, então posso publicar por ela.
5. **Voz:** as canções vão ter voz (sua, de alguém da equipe ou gerada) ou só instrumental na v1?
