"""Вычислительный эксперимент сравнения стратегий пробирования (Глава 3)."""
import json
import random
import matplotlib.pyplot as plt
from hash_table import HashTable

def run_benchmark(m=997, trials=40, queries=80):
    random.seed(42)
    alphas = [round(0.1 * i, 1) for i in range(1, 10)]
    strats = ["linear", "quadratic", "double"]
    data = {s: {"u": [], "s": [], "cl": []} for s in strats}

    for a in alphas:
        n = int(m * a)
        for st in strats:
            u_sum, s_sum, cl_sum = 0.0, 0.0, 0.0
            for _ in range(trials):
                ht = HashTable(capacity=m, strategy=st)
                keys = random.sample(range(1000000), n)
                for k in keys:
                    ht.insert(k)
                q_miss = random.sample(range(1000000, 2000000), queries)
                q_hit = random.sample(keys, min(queries, len(keys)))
                u_sum += sum(ht.search(q)[1] for q in q_miss) / queries
                s_sum += sum(ht.search(q)[1] for q in q_hit) / len(q_hit)
                clusters = ht.find_clusters(min_len=1)
                cl_sum += max((l for _, l in clusters), default=0)
            data[st]["u"].append(round(u_sum / trials, 2))
            data[st]["s"].append(round(s_sum / trials, 2))
            data[st]["cl"].append(round(cl_sum / trials, 1))
    return alphas, data

def plot_results(alphas, data):
    plt.figure(figsize=(7.5, 4.4), dpi=220)
    styles = [("linear", "Линейное пробирование", "o-", "#DC2626"),
              ("quadratic", "Квадратичное пробирование", "s--", "#D97706"),
              ("double", "Двойное хеширование", "^-", "#2563EB")]
    for k, lbl, mk, col in styles:
        plt.plot(alphas, data[k]["u"], mk, color=col, lw=2, label=lbl)
    plt.plot(alphas, [round(1/(1-a), 2) for a in alphas], ":", color="#0F172A", lw=1.6, label="Теория 1/(1 - alpha)")
    plt.xlabel("Коэффициент заполнения (alpha)", fontsize=10)
    plt.ylabel("Среднее число проб (неудачный поиск)", fontsize=10)
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.legend(fontsize=9)
    plt.tight_layout()
    plt.savefig("exp_probes.png", dpi=220)
    plt.close()

    plt.figure(figsize=(7.5, 4.4), dpi=220)
    for k, lbl, mk, col in styles:
        plt.plot(alphas, data[k]["cl"], mk, color=col, lw=2, label=lbl)
    plt.xlabel("Коэффициент заполнения (alpha)", fontsize=10)
    plt.ylabel("Средняя максимальная длина кластера", fontsize=10)
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.legend(fontsize=9)
    plt.tight_layout()
    plt.savefig("exp_clusters.png", dpi=220)
    plt.close()

if __name__ == "__main__":
    alphas, data = run_benchmark()
    with open("exp_results.json", "w", encoding="utf-8") as f:
        json.dump({"alphas": alphas, "data": data}, f, ensure_ascii=False, indent=2)
    plot_results(alphas, data)
    print("Alphas:", alphas)
    for s in data:
        print(s, "unsuccessful:", data[s]["u"], "max_cluster:", data[s]["cl"])
