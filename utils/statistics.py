"""Módulo para cálculos estatísticos"""

import pandas as pd
import numpy as np
from typing import Dict, List


class StatisticsCalculator:
    """Classe para cálculos estatísticos"""
    
    def __init__(self, data: pd.DataFrame):
        """Inicializa com um DataFrame"""
        self.data = data
        self.numeric_columns = data.select_dtypes(include=[np.number]).columns.tolist()
    
    def descriptive_stats(self) -> pd.DataFrame:
        """Retorna estatísticas descritivas"""
        return self.data.describe()
    
    def correlation_matrix(self) -> pd.DataFrame:
        """Calcula matriz de correlação"""
        if len(self.numeric_columns) < 2:
            return pd.DataFrame()
        return self.data[self.numeric_columns].corr()
    
    def missing_values(self) -> pd.Series:
        """Retorna contagem de valores ausentes"""
        return self.data.isnull().sum()
    
    def outliers(self, column: str, method: str = 'iqr') -> pd.Series:
        """Detecta outliers em uma coluna numérica"""
        if column not in self.numeric_columns:
            raise ValueError(f"Coluna '{column}' não é numérica")
        
        if method == 'iqr':
            Q1 = self.data[column].quantile(0.25)
            Q3 = self.data[column].quantile(0.75)
            IQR = Q3 - Q1
            lower_bound = Q1 - 1.5 * IQR
            upper_bound = Q3 + 1.5 * IQR
            
            return self.data[
                (self.data[column] < lower_bound) | 
                (self.data[column] > upper_bound)
            ]
    
    def get_summary(self) -> Dict:
        """Retorna resumo estatístico completo"""
        return {
            'shape': self.data.shape,
            'numeric_columns': self.numeric_columns,
            'categorical_columns': list(set(self.data.columns) - set(self.numeric_columns)),
            'missing_values': self.missing_values().to_dict(),
            'descriptive_stats': self.descriptive_stats().to_dict()
        }

