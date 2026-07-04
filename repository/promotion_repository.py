"""
Repositório responsável por controlar quais promoções já foram postadas,
evitando duplicidade no canal. Persiste em um arquivo JSON simples.
"""

import json
import os
from pathlib import Path

from domain.promotion import Promotion


class PromotionRepository:
    def __init__(self, storage_path: str):
        self.storage_path = Path(storage_path)
        self._garantir_arquivo_existe()

    def _garantir_arquivo_existe(self) -> None:
        self.storage_path.parent.mkdir(parents=True, exist_ok=True)
        if not self.storage_path.exists():
            self._salvar_ids(set())

    def _carregar_ids(self) -> set[str]:
        with open(self.storage_path, "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)
            return set(dados.get("posted_ids", []))

    def _salvar_ids(self, ids: set[str]) -> None:
        with open(self.storage_path, "w", encoding="utf-8") as arquivo:
            json.dump({"posted_ids": list(ids)}, arquivo, ensure_ascii=False, indent=2)

    def already_posted(self, promotion: Promotion) -> bool:
        """Verifica se essa promoção já foi postada antes."""
        ids_existentes = self._carregar_ids()
        return promotion.unique_id in ids_existentes

    def mark_as_posted(self, promotion: Promotion) -> None:
        """Registra a promoção como postada."""
        ids_existentes = self._carregar_ids()
        ids_existentes.add(promotion.unique_id)
        self._salvar_ids(ids_existentes)

    def filter_unposted(self, promotions: list[Promotion]) -> list[Promotion]:
        """Recebe uma lista de promoções e retorna só as que ainda não foram postadas."""
        ids_existentes = self._carregar_ids()
        return [p for p in promotions if p.unique_id not in ids_existentes]
