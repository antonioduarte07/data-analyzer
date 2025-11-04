#!/usr/bin/env python3
"""
Data Analyzer - Ferramenta de análise exploratória de dados
Autor: Antonio Davi Duarte
"""

import sys
import argparse
from pathlib import Path
from utils.data_loader import DataLoader
from utils.statistics import StatisticsCalculator
from utils.visualizer import DataVisualizer


class DataAnalyzer:
    """Classe principal para análise de dados"""
    
    def __init__(self, file_path: str):
        """Inicializa o analisador com um arquivo de dados"""
        self.loader = DataLoader(file_path)
        self.data = self.loader.load()
        self.stats = StatisticsCalculator(self.data)
        self.visualizer = DataVisualizer(self.data)
        
    def summarize(self):
        """Exibe resumo estatístico dos dados"""
        print("\n" + "="*60)
        print("📊 RESUMO ESTATÍSTICO")
        print("="*60)
        
        print(f"\n📁 Arquivo: {self.loader.file_path}")
        print(f"📏 Dimensões: {self.data.shape[0]} linhas × {self.data.shape[1]} colunas")
        
        # Informações gerais
        print("\n" + "-"*60)
        print("ℹ️  INFORMAÇÕES GERAIS")
        print("-"*60)
        print(self.data.info())
        
        # Valores ausentes
        missing = self.data.isnull().sum()
        if missing.any():
            print("\n" + "-"*60)
            print("⚠️  VALORES AUSENTES")
            print("-"*60)
            print(missing[missing > 0])
        else:
            print("\n✅ Nenhum valor ausente encontrado!")
        
        # Estatísticas descritivas
        print("\n" + "-"*60)
        print("📈 ESTATÍSTICAS DESCRITIVAS")
        print("-"*60)
        print(self.data.describe())
        
        # Primeiras linhas
        print("\n" + "-"*60)
        print("👀 PRIMEIRAS LINHAS")
        print("-"*60)
        print(self.data.head())
        
    def analyze(self, visualize: bool = False):
        """Realiza análise completa dos dados"""
        self.summarize()
        
        if visualize:
            print("\n" + "="*60)
            print("📊 GERANDO VISUALIZAÇÕES...")
            print("="*60)
            
            # Criar diretório para gráficos
            output_dir = Path("reports/visualizations")
            output_dir.mkdir(parents=True, exist_ok=True)
            
            # Gerar visualizações
            self.visualizer.plot_distributions(output_dir)
            self.visualizer.plot_correlations(output_dir)
            self.visualizer.plot_boxplots(output_dir)
            
            print(f"\n✅ Visualizações salvas em: {output_dir}")
    
    def export_report(self, output_path: str):
        """Exporta relatório em formato HTML"""
        report_path = Path(output_path)
        report_path.parent.mkdir(parents=True, exist_ok=True)
        
        html_content = f"""
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Relatório de Análise - {self.loader.file_path}</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 20px; background: #f5f5f5; }}
        .container {{ max-width: 1200px; margin: 0 auto; background: white; padding: 20px; border-radius: 10px; }}
        h1 {{ color: #333; }}
        table {{ width: 100%; border-collapse: collapse; margin: 20px 0; }}
        th, td {{ padding: 10px; text-align: left; border-bottom: 1px solid #ddd; }}
        th {{ background-color: #6366f1; color: white; }}
        .stats {{ background: #f9f9f9; padding: 15px; border-radius: 5px; }}
    </style>
</head>
<body>
    <div class="container">
        <h1>📊 Relatório de Análise de Dados</h1>
        <p><strong>Arquivo:</strong> {self.loader.file_path}</p>
        <p><strong>Dimensões:</strong> {self.data.shape[0]} linhas × {self.data.shape[1]} colunas</p>
        
        <h2>Estatísticas Descritivas</h2>
        <div class="stats">
            {self.data.describe().to_html()}
        </div>
        
        <h2>Primeiras Linhas</h2>
        {self.data.head(10).to_html()}
    </div>
</body>
</html>
        """
        
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        print(f"\n✅ Relatório exportado para: {report_path}")


def main():
    parser = argparse.ArgumentParser(
        description='Ferramenta de análise exploratória de dados'
    )
    parser.add_argument('file', help='Caminho para o arquivo de dados (CSV, Excel, JSON)')
    parser.add_argument('--visualize', '-v', action='store_true',
                       help='Gerar visualizações dos dados')
    parser.add_argument('--export', '-e', type=str,
                       help='Exportar relatório HTML')
    
    args = parser.parse_args()
    
    try:
        analyzer = DataAnalyzer(args.file)
        
        if args.export:
            analyzer.export_report(args.export)
        else:
            analyzer.analyze(visualize=args.visualize)
            
    except FileNotFoundError:
        print(f"❌ Erro: Arquivo '{args.file}' não encontrado!")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Erro: {str(e)}")
        sys.exit(1)


if __name__ == '__main__':
    main()

