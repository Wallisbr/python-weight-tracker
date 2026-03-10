import csv
import os
from datetime import date
import matplotlib.pyplot as plt

DATA_DIR = "data"
DATA_FILE = os.path.join(DATA_DIR, "peso.csv")


def inicializar():
    os.makedirs(DATA_DIR, exist_ok=True)
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["data", "peso_kg"])


def registrar_peso():
    try:
        peso = float(input("Digite seu peso atual (kg): "))
        hoje = date.today().isoformat()
        with open(DATA_FILE, "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([hoje, peso])
        print(f"✅ Peso {peso}kg registrado em {hoje}!")
    except ValueError:
        print("❌ Valor inválido. Digite um número.")


def ver_historico():
    with open(DATA_FILE, "r") as f:
        reader = csv.DictReader(f)
        registros = list(reader)
    if not registros:
        print("Nenhum registro encontrado.")
        return
    print(f"\n{'Data':<15} {'Peso (kg)':<10}")
    print("-" * 25)
    for r in registros:
        print(f"{r['data']:<15} {r['peso_kg']:<10}")
    print()


def gerar_grafico():
    with open(DATA_FILE, "r") as f:
        reader = csv.DictReader(f)
        registros = list(reader)
    if len(registros) < 2:
        print("⚠️  Registre pelo menos 2 pesos para gerar o gráfico.")
        return
    datas = [r["data"] for r in registros]
    pesos = [float(r["peso_kg"]) for r in registros]
    plt.figure(figsize=(10, 5))
    plt.plot(datas, pesos, marker="o", color="#3776AB", linewidth=2)
    plt.title("Evolução de Peso", fontsize=16)
    plt.xlabel("Data")
    plt.ylabel("Peso (kg)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.savefig("data/grafico_peso.png")
    plt.show()
    print("📈 Gráfico salvo em data/grafico_peso.png")


def menu():
    inicializar()
    opcoes = {
        "1": registrar_peso,
        "2": ver_historico,
        "3": gerar_grafico,
    }
    while True:
        print("\n===== 📊 Weight Tracker =====")
        print("[1] Registrar peso")
        print("[2] Ver histórico")
        print("[3] Gerar gráfico")
        print("[4] Sair")
        escolha = input("Escolha uma opção: ").strip()
        if escolha == "4":
            print("Até logo! 💪")
            break
        elif escolha in opcoes:
            opcoes[escolha]()
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    menu()
