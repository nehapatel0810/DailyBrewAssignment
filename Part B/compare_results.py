
import csv
import statistics

# Groq GPT-OSS 20B pricing per million tokens
INPUT_PRICE = 0.17
OUTPUT_PRICE = 0.36

def read_results(filename):
    with open(filename, "r", encoding="utf-8") as file:
        return list(csv.DictReader(file))

baseline = read_results("Part B/eval/baseline_results.csv")
improved = read_results("Part B/eval/improved_results.csv")

def total(results, column):
    return sum(int(row[column]) for row in results)

def average_latency(results):
    return statistics.mean(
        float(row["latency_seconds"]) for row in results
    )

def cost_per_1000(results):
    input_tokens = total(results, "input_tokens")
    output_tokens = total(results, "output_tokens")

    cost = (
        input_tokens * INPUT_PRICE / 1_000_000
        + output_tokens * OUTPUT_PRICE / 1_000_000
    )

    return cost * 1000 / len(results)

baseline_input = total(baseline, "input_tokens")
improved_input = total(improved, "input_tokens")

reduction = (
    (baseline_input - improved_input) / baseline_input
) * 100

baseline_cost = cost_per_1000(baseline)
improved_cost = cost_per_1000(improved)

cost_saving = (
    (baseline_cost - improved_cost) / baseline_cost
) * 100

print("\n===== BASELINE vs IMPROVED =====")
print("Questions tested:", len(baseline))

print("\nTotal Input Tokens:")
print("Baseline:", baseline_input)
print("Improved:", improved_input)
print("Reduction:", round(reduction, 2), "%")

print("\nTotal Output Tokens:")
print("Baseline:", total(baseline, "output_tokens"))
print("Improved:", total(improved, "output_tokens"))

print("\nAverage Latency:")
print("Baseline:", round(average_latency(baseline), 2), "seconds")
print("Improved:", round(average_latency(improved), 2), "seconds")

print("\nEstimated Cost per 1,000 Questions:")
print("Baseline: $", round(baseline_cost, 4))
print("Improved: $", round(improved_cost, 4))
print("Cost Reduction:", round(cost_saving, 2), "%")

print("\n===== COMPARISON COMPLETED =====")
