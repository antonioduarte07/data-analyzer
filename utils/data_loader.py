"""Módulo para carregamento de dados de diferentes formatos"""

import pandas as pd
from pathlib import Path


class DataLoader:
    """Classe para carregar dados de diferentes formatos"""
    
    def __init__(self, file_path: str):
        """Inicializa o loader com o caminho do arquivo"""
        self.file_path = Path(file_path)
        
        if not self.file_path.exists():
            raise FileNotFoundError(f"Arquivo não encontrado: {file_path}")
    
    def load(self) -> pd.DataFrame:
        """Carrega dados baseado na extensão do arquivo"""
        extension = self.file_path.suffix.lower()
        
        if extension == '.csv':
            return pd.read_csv(self.file_path)
        elif extension in ['.xlsx', '.xls']:
            return pd.read_excel(self.file_path)
        elif extension == '.json':
            return pd.read_json(self.file_path)
        else:
            raise ValueError(f"Formato não suportado: {extension}")
    
    def get_info(self) -> dict:
        """Retorna informações sobre o dataset"""
        data = self.load()
        return {
            'shape': data.shape,
            'columns': list(data.columns),
            'dtypes': data.dtypes.to_dict(),
            'missing': data.isnull().sum().to_dict()
        }

