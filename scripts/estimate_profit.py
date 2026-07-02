#!/usr/bin/env python3
"""Estimate PRL cloud GPU mining profit for historical scenario analysis."""

from __future__ import annotations

import argparse
import math


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Estimate PRL RTX 4090 mining profit using a simple hourly model."
    )
    parser.add_argument("--capital-rmb", type=float, default=100000)
    parser.add_argument("--days", type=float, default=14)
    parser.add_argument("--rent-usdt-hour", type=float, default=0.5)
    parser.add_argument("--value-usdt-hour", type=float, default=0.7)
    parser.add_argument("--pool-fee-pct", type=float, default=3.0)
    parser.add_argument("--trading-fee-pct", type=float, default=0.1)
    parser.add_argument("--slippage-pct", type=float, default=2.0)
    parser.add_argument("--usdt-cny", type=float, default=7.1)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    capital_usdt = args.capital_rmb / args.usdt_cny
    hours = args.days * 24
    cost_per_gpu = args.rent_usdt_hour * hours
    gpu_count = math.floor(capital_usdt / cost_per_gpu) if cost_per_gpu > 0 else 0

    friction = (
        args.pool_fee_pct + args.trading_fee_pct + args.slippage_pct
    ) / 100
    effective_value_per_hour = args.value_usdt_hour * (1 - friction)
    revenue_per_gpu = effective_value_per_hour * hours
    profit_per_gpu = revenue_per_gpu - cost_per_gpu

    total_cost = gpu_count * cost_per_gpu
    total_revenue = gpu_count * revenue_per_gpu
    total_profit_usdt = total_revenue - total_cost
    total_profit_rmb = total_profit_usdt * args.usdt_cny
    unused_usdt = capital_usdt - total_cost

    print("PRL RTX 4090 mining model")
    print("-------------------------")
    print(f"Capital: {args.capital_rmb:,.2f} RMB ({capital_usdt:,.2f} USDT)")
    print(f"Days: {args.days:g}, hours: {hours:g}")
    print(f"Rent per GPU: {args.rent_usdt_hour:.4f} USDT/hour")
    print(f"Gross value per GPU: {args.value_usdt_hour:.4f} USDT/hour")
    print(f"Total friction: {friction:.2%}")
    print(f"Effective value per GPU: {effective_value_per_hour:.4f} USDT/hour")
    print(f"GPU count affordable: {gpu_count}")
    print(f"Cost per GPU: {cost_per_gpu:.2f} USDT")
    print(f"Revenue per GPU: {revenue_per_gpu:.2f} USDT")
    print(f"Profit per GPU: {profit_per_gpu:.2f} USDT")
    print(f"Total cost used: {total_cost:,.2f} USDT")
    print(f"Unused capital: {unused_usdt:,.2f} USDT")
    print(f"Estimated total profit: {total_profit_usdt:,.2f} USDT")
    print(f"Estimated total profit: {total_profit_rmb:,.2f} RMB")


if __name__ == "__main__":
    main()

