from pathlib import Path
from typing import Dict, Any, Optional
import json

from ..core.config import settings
from ..core.logger import log


class ConfigRepository:
    """Repositório para configurações dinâmicas"""

    def __init__(self):
        self.config_file = settings.data_dir / "config.json"
        self._ensure_config_file()

    def _ensure_config_file(self) -> None:
        """Garante que arquivo de configuração existe"""
        if not self.config_file.exists():
            self.config_file.parent.mkdir(parents=True, exist_ok=True)

            default_config = {
                'data_mappings': {
                    'AP': {
                        'date': 'Data Pagamento',
                        'fees': 'Valor Local',
                        'company': 'Empresa',
                        'revenue': 0
                    },
                    'AR': {
                        'date': 'Data Recebimento',
                        'revenue': 'Valor',
                        'company': 'Cliente'
                    }
                },
                'validation_rules': {
                    'required_fields': ['date', 'company', 'period'],
                    'currency_fields': ['revenue', 'fees', 'profit']
                },
                'consolidation_rules': {
                    'duplicate_threshold': 0.95,
                    'conflict_resolution': 'keep_existing'
                }
            }

            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(default_config, f, indent=2)

    def get_data_mapping(self, category: str) -> Dict[str, Any]:
        """Retorna mapeamento de dados para categoria"""
        config = self._load_config()
        return config.get('data_mappings', {}).get(category, {})

    def get_validation_rules(self) -> Dict[str, Any]:
        """Retorna regras de validação"""
        config = self._load_config()
        return config.get('validation_rules', {})

    def get_consolidation_rules(self) -> Dict[str, Any]:
        """Retorna regras de consolidação"""
        config = self._load_config()
        return config.get('consolidation_rules', {})

    def update_data_mapping(self, category: str, mapping: Dict[str, Any]) -> None:
        """Atualiza mapeamento de dados"""
        config = self._load_config()
        if 'data_mappings' not in config:
            config['data_mappings'] = {}

        config['data_mappings'][category] = mapping
        self._save_config(config)

        log.info(f"Mapeamento de dados atualizado para categoria: {category}")

    def _load_config(self) -> Dict[str, Any]:
        """Carrega configuração do arquivo"""
        try:
            with open(self.config_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            log.error(f"Erro ao carregar configuração: {e}")
            return {}

    def _save_config(self, config: Dict[str, Any]) -> None:
        """Salva configuração no arquivo"""
        try:
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(config, f, indent=2)
        except Exception as e:
            log.error(f"Erro ao salvar configuração: {e}")
            raise