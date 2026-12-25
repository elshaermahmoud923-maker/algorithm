import io
import time
import numpy as np
import pandas as pd


def load_prices(csv_path=None):
    if csv_path is not None:
        df = pd.read_csv(csv_path)
        return df["close"].astype(float).tolist(), df["date"].tolist() if "date" in df.columns else list(range(len(df)))

    sample_csv = """date,close
2026-01-01,100
2026-01-02,104
2026-01-03,98
2026-01-04,102
2026-01-05,115
2026-01-06,112
2026-01-07,121
2026-01-08,119
"""
    df = pd.read_csv(io.StringIO(sample_csv))
    return df["close"].astype(float).tolist(), df["date"].tolist()


def max_crossing_subarray(diffs, low, mid, high):
    left_sum = float("-inf")
    curr_sum = 0.0
    max_left = mid
    for i in range(mid, low - 1, -1):
        curr_sum += diffs[i]
        if curr_sum > left_sum:
            left_sum = curr_sum
            max_left = i

    right_sum = float("-inf")
    curr_sum = 0.0
    max_right = mid + 1
    for j in range(mid + 1, high + 1):
        curr_sum += diffs[j]
        if curr_sum > right_sum:
            right_sum = curr_sum
            max_right = j

    return max_left, max_right, left_sum + right_sum


def max_subarray_dc(diffs, low, high):
    if low == high:
        return low, high, diffs[low]

    mid = (low + high) // 2

    left_low, left_high, left_sum = max_subarray_dc(diffs, low, mid)
    right_low, right_high, right_sum = max_subarray_dc(diffs, mid + 1, high)
    cross_low, cross_high, cross_sum = max_crossing_subarray(diffs, low, mid, high)

    if left_sum >= right_sum and left_sum >= cross_sum:
        return left_low, left_high, left_sum
    if right_sum >= left_sum and right_sum >= cross_sum:
        return right_low, right_high, right_sum
    return cross_low, cross_high, cross_sum


def best_profit_divide_and_conquer(prices):
    if len(prices) < 2:
        return 0, 0, 0.0

    diffs = [prices[i] - prices[i - 1] for i in range(1, len(prices))]
    start_idx, end_idx, max_profit = max_subarray_dc(diffs, 0, len(diffs) - 1)

    if max_profit <= 0:
        return 0, 0, 0.0

    buy_day = start_idx
    sell_day = end_idx + 1
    return buy_day, sell_day, max_profit


def best_profit_linear_scan(prices):
    if len(prices) < 2:
        return 0, 0, 0.0

    min_price = prices[0]
    min_day = 0
    max_profit = 0.0
    buy_day = 0
    sell_day = 0

    for i in range(1, len(prices)):
        profit = prices[i] - min_price
        if profit > max_profit:
            max_profit = profit
            buy_day = min_day
            sell_day = i
        if prices[i] < min_price:
            min_price = prices[i]
            min_day = i

    return buy_day, sell_day, max_profit


def benchmark_methods(n_values=(1000, 5000, 20000, 100000)):
    rng = np.random.default_rng(42)
    rows = []
    for n in n_values:
        prices = (100 + np.cumsum(rng.normal(0, 1, size=n))).tolist()

        t0 = time.perf_counter()
        dc_res = best_profit_divide_and_conquer(prices)
        dc_time = time.perf_counter() - t0

        t0 = time.perf_counter()
        lin_res = best_profit_linear_scan(prices)
        lin_time = time.perf_counter() - t0

        rows.append({
            "n": n,
            "dc_profit": round(dc_res[2], 4),
            "lin_profit": round(lin_res[2], 4),
            "dc_sec": dc_time,
            "lin_sec": lin_time,
        })
    return pd.DataFrame(rows)


if name == "main":
    prices, dates = load_prices(csv_path=None)

    dc_buy, dc_sell, dc_profit = best_profit_divide_and_conquer(prices)
    lin_buy, lin_sell, lin_profit = best_profit_linear_scan(prices)

    print(f"D&C -> Buy: {dates[dc_buy]} ({prices[dc_buy]}), Sell: {dates[dc_sell]} ({prices[dc_sell]}), Profit: {dc_profit}")
    print(f"Linear -> Buy: {dates[lin_buy]} ({prices[lin_buy]}), Sell: {dates[lin_sell]} ({prices[lin_sell]}), Profit: {lin_profit}")

    bench_df = benchmark_methods()
    print(bench_df.to_string(index=False))