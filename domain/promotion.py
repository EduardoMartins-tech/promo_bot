"""
Entidade de domínio que representa uma promoção.
Não depende de nenhuma camada externa (scraper, bot, etc) — é um objeto puro.
"""

from dataclasses import dataclass, field
from datetime import datetime
import hashlib


@dataclass
class Promotion:
    title: str
    original_price: float
    discounted_price: float
    url: str
    store: str
    image_url: str | None = None
    scraped_at: datetime = field(default_factory=datetime.utcnow)

    @property
    def discount_percent(self) -> float:
        """Calcula o percentual de desconto com base nos preços."""
        if self.original_price <= 0:
            return 0.0
        desconto = (self.original_price - self.discounted_price) / self.original_price
        return round(desconto * 100, 1)

    @property
    def unique_id(self) -> str:
        """
        Gera um identificador único e estável para a promoção,
        usado para não postar a mesma oferta duas vezes.
        Baseado na URL (normalmente única por produto/oferta).
        """
        return hashlib.sha256(self.url.encode("utf-8")).hexdigest()

    def to_dict(self) -> dict:
        return {
            "title": self.title,
            "original_price": self.original_price,
            "discounted_price": self.discounted_price,
            "url": self.url,
            "store": self.store,
            "image_url": self.image_url,
            "discount_percent": self.discount_percent,
            "scraped_at": self.scraped_at.isoformat(),
        }
