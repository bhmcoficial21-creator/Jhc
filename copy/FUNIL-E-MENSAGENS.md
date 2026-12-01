# Funil, ofertas e mensagens

## Funil
```
Anúncio (Reels/Stories)
  → Página de vendas (vendas/index.html)
    → Checkout (Kiwify ou Hotmart): produto R$ 19,90
        + Order bump 1: Canção com o nome do bebê (R$ 12,90)
        + Order bump 2: Pacote Noites Difíceis (R$ 9,90)
      → Upsell: Guia do Sono por Idade + Plano de 7 noites (R$ 37)
        → (recusou) Downsell: Plano de 7 noites, só ele (R$ 17)
          → Página de obrigado + e-mail de acesso
            → App (app/index.html)
```

## Order bump 1: Canção com o nome do bebê
**Título no checkout:** 🎵 SIM! Quero uma canção de ninar com o nome do meu bebê
**Texto:** "Uma canção de ninar cantada, feita com o nome do seu bebê. Fica no seu app em até 24 horas. De presente para a família, vira lembrança para sempre."
**Como entregar:** um campo "Nome do bebê" no checkout. Gravar a partir de um modelo fixo (a mesma melodia, trocando só o nome) com voz humana ou voz gerada com licença comercial. Para começar, 1 melodia e 1 voz.

## Order bump 2: Pacote Noites Difíceis
**Texto:** "Sons extras (máquina de lavar, carro andando, aspirador), canções cantadas em versão estendida de 1 hora e um guia de cólica, gases e dentinhos."

## Upsell: Guia do Sono por Idade + Plano de 7 noites
**Página:** "Espera! Seu pedido está quase pronto."
**Texto:** "A Canção de Acalanta acalma na hora. O Plano de 7 noites ajuda a criar o hábito: uma pequena mudança por noite, do ritual da tarde até a última mamada, para o bebê aprender a hora de dormir. Sem método de deixar chorar."
**Preço:** R$ 37 (só nesta página).

## Downsell
"Tudo bem! Que tal só o Plano de 7 noites, por R$ 17?"

---

## E-mail de acesso (enviado pela plataforma logo após a compra)
**Assunto:** Sua Canção de Acalanta chegou 🌙 (abra no celular)

> Oi! Que bom ter você aqui.
>
> **Seu acesso:** [LINK DO APP]
>
> **Como deixar como app no celular (30 segundos):**
> - **iPhone:** abra o link no Safari → toque em Compartilhar (quadrado com a seta) → "Adicionar à Tela de Início".
> - **Android:** abra no Chrome → toque nos 3 pontinhos → "Instalar app" ou "Adicionar à tela inicial".
>
> **Na primeira vez, teste já:** toque em "Bebê chorando agora" e veja como funciona antes de precisar.
>
> **Para usar com segurança:** celular a uns 2 metros do berço, volume baixo e timer ligado.
>
> Qualquer dúvida, é só responder este e-mail.
> Boas noites para vocês. 💛
> Equipe Canção de Acalanta

## Mensagem de WhatsApp (se tiver automação)
> Oi, [Nome]! Sua Canção de Acalanta está liberada 🌙 Acesse pelo celular: [LINK]. Dica: salve na tela inicial para abrir rápido na hora do choro.

## E-mail do dia seguinte (pedir depoimento)
**Assunto:** Como foi a noite?
> Oi! Você usou a Canção de Acalanta ontem? Me conta numa frase como foi. Se puder, mande um áudio ou print. Com a sua permissão, isso ajuda outros pais que estão passando pelo mesmo. 💛

---

## Proteção do acesso (decidir amanhã)
| Opção | Prós | Contras | Tempo |
|---|---|---|---|
| **A. Link "secreto"** (URL difícil de adivinhar) | Pronto hoje, zero atrito | Quem tem o link compartilha | 0h |
| **B. Área de membros da plataforma** (Kiwify/Hotmart) com um botão para o app | Login da plataforma | O app continua num link aberto | 1h |
| **C. Login por e-mail** (Supabase + webhook da plataforma liberando quem comprou) | Só quem comprou entra | Mais trabalho, e um passo a mais para a mãe cansada | 4–6h |

**Recomendação para lançar em 2 dias:** **A** agora e **C** na semana seguinte. Para um low ticket, o atrito de login costuma custar mais que o compartilhamento.
