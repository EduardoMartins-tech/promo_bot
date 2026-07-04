"""
Interface abstrata para qualquer scraper de promoções.
Cada fonte (Promobit, Pelando, etc) implementa essa interface.
Isso permite trocar/adicionar fontes sem alterar o resto do sistema.
"""

from abc import ABC, abstractmethod

from domain.promotion import Promotion


class BaseScraper(ABC):
    @abstractmethod
    def fetch_promotions(self) -> list[Promotion]:
        """Busca e retorna a lista de promoções encontradas na fonte."""
        raise NotImplementedError
