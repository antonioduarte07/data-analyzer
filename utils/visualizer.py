"""Módulo para visualização de dados"""

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
from pathlib import Path
from typing import Optional


class DataVisualizer:
    """Classe para criar visualizações de dados"""
    
    def __init__(self, data: pd.DataFrame):
        """Inicializa com um DataFrame"""
        self.data = data
        self.numeric_columns = data.select_dtypes(include=[np.number]).columns.tolist()
        
        # Configurar estilo
        sns.set_style("darkgrid")
        plt.rcParams['figure.figsize'] = (12, 8)
        plt.rcParams['font.size'] = 10
    
    def plot_distributions(self, output_dir: Optional[Path] = None):
        """Gera histogramas para colunas numéricas"""
        if not self.numeric_columns:
            print("⚠️  Nenhuma coluna numérica encontrada para visualização")
            return
        
        n_cols = min(3, len(self.numeric_columns))
        n_rows = (len(self.numeric_columns) + n_cols - 1) // n_cols
        
        fig, axes = plt.subplots(n_rows, n_cols, figsize=(15, 5*n_rows))
        axes = axes.flatten() if n_rows > 1 else [axes] if n_cols == 1 else axes
        
        for idx, col in enumerate(self.numeric_columns):
            ax = axes[idx]
            self.data[col].hist(bins=30, ax=ax, color='#6366f1', edgecolor='black')
            ax.set_title(f'Distribuição de {col}', fontsize=12, fontweight='bold')
            ax.set_xlabel(col)
            ax.set_ylabel('Frequência')
            ax.grid(True, alpha=0.3)
        
        # Ocultar eixos extras
        for idx in range(len(self.numeric_columns), len(axes)):
            axes[idx].axis('off')
        
        plt.tight_layout()
        
        if output_dir:
            output_dir.mkdir(parents=True, exist_ok=True)
            plt.savefig(output_dir / 'distributions.png', dpi=300, bbox_inches='tight')
            plt.close()
        else:
            plt.show()
    
    def plot_correlations(self, output_dir: Optional[Path] = None):
        """Gera heatmap de correlações"""
        if len(self.numeric_columns) < 2:
            print("⚠️  Precisa de pelo menos 2 colunas numéricas para correlação")
            return
        
        corr_matrix = self.data[self.numeric_columns].corr()
        
        plt.figure(figsize=(12, 10))
        sns.heatmap(corr_matrix, annot=True, fmt='.2f', cmap='coolwarm', 
                   center=0, square=True, linewidths=1, cbar_kws={"shrink": 0.8})
        plt.title('Matriz de Correlação', fontsize=14, fontweight='bold', pad=20)
        plt.tight_layout()
        
        if output_dir:
            output_dir.mkdir(parents=True, exist_ok=True)
            plt.savefig(output_dir / 'correlations.png', dpi=300, bbox_inches='tight')
            plt.close()
        else:
            plt.show()
    
    def plot_boxplots(self, output_dir: Optional[Path] = None):
        """Gera box plots para detectar outliers"""
        if not self.numeric_columns:
            print("⚠️  Nenhuma coluna numérica encontrada")
            return
        
        n_cols = min(3, len(self.numeric_columns))
        n_rows = (len(self.numeric_columns) + n_cols - 1) // n_cols)
        
        fig, axes = plt.subplots(n_rows, n_cols, figsize=(15, 5*n_rows))
        axes = axes.flatten() if n_rows > 1 else [axes] if n_cols == 1 else axes
        
        for idx, col in enumerate(self.numeric_columns):
            ax = axes[idx]
            self.data.boxplot(column=col, ax=ax, grid=True)
            ax.set_title(f'Box Plot - {col}', fontsize=12, fontweight='bold')
            ax.set_ylabel('Valores')
        
        # Ocultar eixos extras
        for idx in range(len(self.numeric_columns), len(axes)):
            axes[idx].axis('off')
        
        plt.tight_layout()
        
        if output_dir:
            output_dir.mkdir(parents=True, exist_ok=True)
            plt.savefig(output_dir / 'boxplots.png', dpi=300, bbox_inches='tight')
            plt.close()
        else:
            plt.show()
    
    def plot_scatter(self, x: str, y: str, output_dir: Optional[Path] = None):
        """Gera scatter plot entre duas variáveis"""
        if x not in self.numeric_columns or y not in self.numeric_columns:
            raise ValueError("Ambas as colunas devem ser numéricas")
        
        plt.figure(figsize=(10, 6))
        plt.scatter(self.data[x], self.data[y], alpha=0.6, color='#6366f1')
        plt.xlabel(x, fontsize=12)
        plt.ylabel(y, fontsize=12)
        plt.title(f'Scatter Plot: {x} vs {y}', fontsize=14, fontweight='bold')
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        
        if output_dir:
            output_dir.mkdir(parents=True, exist_ok=True)
            plt.savefig(output_dir / f'scatter_{x}_{y}.png', dpi=300, bbox_inches='tight')
            plt.close()
        else:
            plt.show()

