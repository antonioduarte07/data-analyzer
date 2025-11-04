# 📊 Data Analyzer

Ferramenta de análise de dados desenvolvida em Python para processamento, visualização e insights de datasets. Este projeto demonstra habilidades em análise de dados, visualizações, processamento de dados e estatísticas.

## 🚀 Tecnologias Utilizadas

- **Python 3.8+**
- **Pandas** - Manipulação de dados
- **Matplotlib** - Visualizações
- **Seaborn** - Visualizações estatísticas
- **NumPy** - Operações numéricas

## 📦 Funcionalidades

- ✅ Análise exploratória de dados (EDA)
- ✅ Estatísticas descritivas
- ✅ Visualizações gráficas (histogramas, scatter plots, correlações)
- ✅ Detecção de valores ausentes
- ✅ Análise de correlações
- ✅ Exportação de relatórios
- ✅ Suporte para múltiplos formatos (CSV, Excel, JSON)

## 🛠️ Como Executar

### Pré-requisitos

```bash
pip install pandas matplotlib seaborn numpy openpyxl
```

### Uso Básico

```bash
# Análise de um arquivo CSV
python analyzer.py data/sample.csv

# Análise com visualizações
python analyzer.py data/sample.csv --visualize

# Exportar relatório
python analyzer.py data/sample.csv --export report.html
```

## 📈 Exemplos de Visualizações

- Histogramas de distribuição
- Gráficos de correlação
- Box plots para análise de outliers
- Scatter plots para relações entre variáveis
- Heatmaps de correlação

## 📝 Estrutura do Projeto

```
data-analyzer/
├── analyzer.py          # Script principal
├── utils/
│   ├── data_loader.py   # Carregamento de dados
│   ├── statistics.py    # Cálculos estatísticos
│   └── visualizer.py   # Geração de gráficos
├── data/                # Datasets de exemplo
└── reports/             # Relatórios gerados
```

## 🧪 Exemplo de Uso

```python
from analyzer import DataAnalyzer

# Criar instância
analyzer = DataAnalyzer('data/sales.csv')

# Análise básica
analyzer.summarize()

# Visualizações
analyzer.plot_distributions()
analyzer.plot_correlations()
```

## 📄 Licença

Este projeto está sob a licença MIT.

## 👨‍💻 Autor

**Antonio Davi Duarte**

- GitHub: [@antonioduarte07](https://github.com/antonioduarte07)
- LinkedIn: [Antonio Davi](https://www.linkedin.com/in/antonio-davi-a830b433a/)

