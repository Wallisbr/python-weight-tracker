# 📊 Python Weight Tracker

Aplicação de linha de comando para registrar e visualizar sua evolução de peso ao longo do tempo. Os dados são salvos em CSV e um gráfico é gerado automaticamente.

## 🖥️ Funcionalidades

- Registrar peso do dia com data automática
- Listar todos os registros
- Gerar gráfico de evolução com `matplotlib`
- Dados salvos localmente em `data/peso.csv`

## 🚀 Como usar

```bash
# 1. Clone o repositório
git clone https://github.com/Wallisbr/python-weight-tracker.git
cd python-weight-tracker

# 2. Instale as dependências
pip install -r requirements.txt

# 3. Execute
python tracker.py
```

## 📋 Menu

```
[1] Registrar peso
[2] Ver histórico
[3] Gerar gráfico
[4] Sair
```

## 🛠️ Tecnologias

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

- `csv` — armazenamento local
- `matplotlib` — geração de gráficos
- `datetime` — registro automático de data

## 📁 Estrutura

```
python-weight-tracker/
├── tracker.py       # Script principal
├── requirements.txt # Dependências
├── data/
│   └── peso.csv     # Gerado automaticamente
└── README.md
```
