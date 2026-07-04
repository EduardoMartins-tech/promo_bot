# Promo Bot

Automação de canal de promoções no Telegram: busca ofertas, filtra por desconto
mínimo, converte links em links de afiliado e posta automaticamente no canal.

## Arquitetura

Camadas isoladas por responsabilidade:

- `config/` — configurações e variáveis de ambiente
- `domain/` — entidades de domínio (ex: `Promotion`)
- `scrapers/` — coleta de dados nas fontes (Strategy pattern, uma classe por fonte)
- `services/` — regras de negócio (filtro de desconto, link de afiliado, formatação de mensagem)
- `repository/` — controle de promoções já postadas (evita duplicidade)
- `bot/` — publicação no Telegram
- `scheduler/` — orquestra o fluxo completo (scraping → filtro → afiliado → post)

## Status

🚧 Em construção — etapa atual: scaffold do projeto.

## Setup local

```bash
python -m venv venv
source venv/Scripts/activate   # Git Bash no Windows
pip install -r requirements.txt
cp .env.example .env           # depois preencha com seus dados reais
```

## Próximas etapas

- [ ] Bot do Telegram (BotFather + envio de mensagem teste)
- [ ] Scraper do Promobit
- [ ] Serviço de filtro por desconto mínimo
- [ ] Serviço de conversão de link de afiliado
- [ ] Serviço de formatação de mensagem
- [ ] Scheduler (orquestração do fluxo completo)
- [ ] Deploy via GitHub Actions
