"""
Configurações centrais do projeto.
Todas as variáveis sensíveis (tokens, IDs) vêm de variáveis de ambiente (.env),
nunca ficam hardcoded no código.
"""

import os
from dotenv import load_dotenv

# Carrega o arquivo .env se existir (uso local). Em produção (GitHub Actions,
# Railway, etc.) as variáveis já vêm setadas no ambiente diretamente.
load_dotenv()


class Settings:
    # --- Telegram ---
    TELEGRAM_BOT_TOKEN: str = os.getenv("TELEGRAM_BOT_TOKEN", "")
    TELEGRAM_CHANNEL_ID: str = os.getenv("TELEGRAM_CHANNEL_ID", "")

    # --- Afiliados ---
    AMAZON_AFFILIATE_TAG: str = os.getenv("AMAZON_AFFILIATE_TAG", "")
    MERCADOLIVRE_AFFILIATE_ID: str = os.getenv("MERCADOLIVRE_AFFILIATE_ID", "")

    # --- Regras de negócio ---
    MIN_DISCOUNT_PERCENT: int = int(os.getenv("MIN_DISCOUNT_PERCENT", "30"))
    MAX_POSTS_PER_RUN: int = int(os.getenv("MAX_POSTS_PER_RUN", "5"))

    # --- Scraping ---
    SCRAPER_SOURCE_URL: str = os.getenv(
        "SCRAPER_SOURCE_URL", "https://www.promobit.com.br/"
    )
    REQUEST_TIMEOUT_SECONDS: int = int(os.getenv("REQUEST_TIMEOUT_SECONDS", "15"))
    USER_AGENT: str = os.getenv(
        "USER_AGENT",
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36",
    )

    # --- Persistência local ---
    POSTED_HISTORY_PATH: str = os.getenv(
        "POSTED_HISTORY_PATH", "data/posted_history.json"
    )

    @classmethod
    def validate(cls) -> None:
        """Valida se as variáveis obrigatórias foram configuradas."""
        obrigatorias = {
            "TELEGRAM_BOT_TOKEN": cls.TELEGRAM_BOT_TOKEN,
            "TELEGRAM_CHANNEL_ID": cls.TELEGRAM_CHANNEL_ID,
        }
        faltando = [nome for nome, valor in obrigatorias.items() if not valor]
        if faltando:
            raise EnvironmentError(
                f"Variáveis de ambiente obrigatórias não configuradas: {', '.join(faltando)}"
            )


settings = Settings()
