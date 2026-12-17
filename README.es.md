# ARA 1374 — Taller de Lenguas Originarias

[English](README.md) · [Português](README.pt-BR.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="ARA 1374 logo">

> Una mesa de materiales para proyectos de aprendizaje hechos con las comunidades, no sobre ellas.

**Datos ficticios de demo — etiquetados, nunca presentados como pueblos, lenguas o vocabulario reales.** Respeto primero: las comunidades originarias deciden qué se comparte, cómo y por quién. Busca siempre permiso, acredita a narradores/hablantes como deseen y honra el acceso restringido.

## Qué hace

Planifica proyectos educativos inspirados en lenguas originarias: sesiones, lista de materiales y nota de preparación ética (alianza comunitaria, consentimiento, atribución, revisión de la comunidad).

## Funciones

- Plan de sesiones desde los minutos totales/por sesión, con rotación de foco (escuchar → crear → revisar → compartir solo con consentimiento)
- Nota de preparación ética: alianza, consentimiento, atribución, revisión de la comunidad, materiales
- Lista de materiales y bloqueos explícitos antes de cualquier sesión de compartir
- Ningún vocabulario ni contenido cultural inventado: el taller planifica el proceso, las comunidades aportan y aprueban el contenido
- Trilingual interface EN (default) / PT / ES with visible selector and saved preference; READMEs in the three languages.
- Local/private by design: `127.0.0.1:13740` only, Python standard library, zero dependencies.

## Demo (salida real, datos ficticios)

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

Interfaz (panel oscuro premium, paleta/diseño propios):

![print](assets/print.png)

Gráfico generado por el propio código (comando `grafico`, determinista byte a byte):

![grafico](assets/grafico.svg)

## Cómo ejecutarlo

```bash
./bin/ara1374 demo                      # offline demo (fictional, labelled)
./bin/ara1374 plan exemplo/projeto.json   # main command on the example JSON
./bin/ara1374 grafico assets/grafico.svg
./bin/ara1374 serve                     # http://127.0.0.1:13740
./bin/ara1374 --version                 # ara1374 1.0.0
make check                             # tests + chart diff + demo + example
```

Solo local — escucha en `127.0.0.1:13740`, sin red externa, sin CDN, sin telemetría, cero dependencias (solo biblioteca estándar de Python).

## API local

- `GET /` — trilingual page (EN default, PT, ES; preference in localStorage)
- `GET /api/health` → `{"ok":true,"agente":"ara1374","porta":13740}`
- `GET /api/demo` — fictional demo result as JSON
- `POST /api/plan` — main command as JSON (same input as `exemplo/projeto.json`)

## Pruebas

```bash
make check
```

Las pruebas cubren el núcleo, la API/página local y la regla trilingüe (diccionarios EN/PT/ES con claves idénticas, selector, preferencia guardada, READMEs enlazados).

## Privacidad

Todo se ejecuta en tu máquina. Nada se envía a ningún sitio; la única superficie de red es la página local en `127.0.0.1:13740`.

## Límites honestos

Límites honestos: organizador local para registros y planes que aportas. No contiene vocabulario, historias ni hechos lingüísticos originarios reales, no verifica el consentimiento por ti y no sustituye la guía de la comunidad, a los hablantes ni a lingüistas/archivistas calificados. Ante la duda, pregunta a la comunidad — y acepta el «no».

## Licencia

MIT — ver [LICENSE](LICENSE). Copyright (c) 2026 allyxzs.
