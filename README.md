# Beyond Lisbon — J5 Arrábida Experience

Planeador de um dia na Arrábida, feito como prenda de Natal para a equipa J5 da STRIKFORNATO.
Página única (HTML, CSS e JavaScript), sem base de dados, sem API keys e sem build.

## Testar localmente
Abre `index.html` no Chrome ou Safari. Só as fontes vêm da Internet; tudo o resto funciona offline.

## Publicar
1. Cria um repositório no GitHub (ex.: `beyond-lisbon-j5`) e coloca estes ficheiros na raiz.
2. Railway → New Project → Deploy from GitHub repo → escolhe o repositório. O Railway deteta o `Dockerfile`.
3. Settings → Networking → Generate Domain.
4. Gera o QR: `pip install "qrcode[pil]"` e `python generate_qr.py https://o-teu-dominio.up.railway.app`

Alternativa sem servidor: GitHub Pages (Settings → Pages → Deploy from branch `main` / root).

## Onde mexer
Tudo está no `<script>` no fim do `index.html`:
- `P` — pontos de interesse (coordenadas, duração, dias de fecho, curiosidades)
- `R` — restaurantes (tipo de comida, dias de fecho, classificação)
- `PROF` — os quatro dias pré-definidos
- `drive()` — estimativa dos tempos de condução

## Limitações
Guia pessoal e não oficial. Tempos de condução estimados (sem trânsito real). Coordenadas aproximadas.
Classificações são instantâneos de 2026, não dados em tempo real. Confirma horários, ponto de encontro do voucher e acessos sazonais.
