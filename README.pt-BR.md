# ARA 1374 — Ateliê de Línguas Originárias

[English](README.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="ARA 1374 logo">

> Uma mesa de materiais para projetos de aprendizagem feitos com as comunidades, não sobre elas.

**Dados fictícios de demo — rotulados, nunca apresentados como povos, línguas ou vocabulário reais.** Respeito primeiro: as comunidades originárias decidem o que é compartilhado, como e por quem. Busque sempre permissão, credite narradores/falantes como eles desejarem e honre o acesso restrito.

## O que faz

Planeja projetos educativos inspirados em línguas originárias: sessões, checklist de materiais e nota de prontidão ética (parceria comunitária, consentimento, atribuição, revisão da comunidade).

## Recursos

- Plano de sessões a partir dos minutos totais/por sessão, com rotação de foco (ouvir → criar → revisar → compartilhar só com consentimento)
- Nota de prontidão ética: parceria, consentimento, atribuição, revisão da comunidade, materiais
- Checklist de materiais e bloqueios explícitos antes de qualquer sessão de compartilhamento
- Nenhum vocabulário ou conteúdo cultural inventado: o ateliê planeja o processo, as comunidades fornecem e aprovam o conteúdo
- Trilingual interface EN (default) / PT / ES with visible selector and saved preference; READMEs in the three languages.
- Local/private by design: `127.0.0.1:13740` only, Python standard library, zero dependencies.

## Demo (saída real, dados fictícios)

```console
$ ./bin/ara1374 demo
ARA 1374 — Indigenous Languages Atelier (fictional demo, 2026-12-17)
Listening to Place Names (fictional example project) · middle-school class (fictional)
- Session 1 — Listen & learn (with permission) · 60 min · materials: paper maps (blank), colored pencils, audio recorder (only with permission), notebooks
- Session 2 — Create together · 60 min · materials: paper maps (blank), colored pencils, audio recorder (only with permission), notebooks
- Session 3 — Community review · 60 min · materials: paper maps (blank), colored pencils, audio recorder (only with permission), notebooks
- Session 4 — Share (consent granted) · 60 min · materials: paper maps (blank), colored pencils, audio recorder (only with permission), notebooks
4 sessions · readiness 100/100 · 240 min · 4 materials · can_share=True · warnings: fictional_data
```

Interface (dashboard escuro premium, paleta/layout próprios):

![print](assets/print.png)

Gráfico gerado pelo próprio código (comando `grafico`, determinístico byte a byte):

![grafico](assets/grafico.svg)

## Como rodar

```bash
./bin/ara1374 demo                      # offline demo (fictional, labelled)
./bin/ara1374 plan exemplo/projeto.json   # main command on the example JSON
./bin/ara1374 grafico assets/grafico.svg
./bin/ara1374 serve                     # http://127.0.0.1:13740
./bin/ara1374 --version                 # ara1374 1.0.0
make check                             # tests + chart diff + demo + example
```

Só local — escuta em `127.0.0.1:13740`, sem rede externa, sem CDN, sem telemetria, zero dependências (só biblioteca padrão de Python).

## API local

- `GET /` — trilingual page (EN default, PT, ES; preference in localStorage)
- `GET /api/health` → `{"ok":true,"agente":"ara1374","porta":13740}`
- `GET /api/demo` — fictional demo result as JSON
- `POST /api/plan` — main command as JSON (same input as `exemplo/projeto.json`)

## Testes

```bash
make check
```

Os testes cobrem o núcleo, a API/página local e a regra trilíngue (dicionários EN/PT/ES com chaves idênticas, seletor, preferência salva, READMEs linkados).

## Privacidade

Tudo roda na sua máquina. Nada é enviado para lugar nenhum; a única superfície de rede é a página local em `127.0.0.1:13740`.

## Limites honestos

Limites honestos: organizador local para registros e planos fornecidos por você. Não contém vocabulário, histórias ou fatos linguísticos originários reais, não verifica consentimento por você e não substitui a orientação da comunidade, falantes ou linguistas/arquivistas qualificados. Na dúvida, pergunte à comunidade — e aceite o “não”.

## Licença

MIT — veja [LICENSE](LICENSE). Copyright (c) 2026 allyxzs.
