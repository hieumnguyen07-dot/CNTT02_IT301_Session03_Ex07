"""Tính số dư tiết kiệm online tự tái tục trên ví MoMo."""


def balance_after(principal, rate, years):
    if years == 0:
        return principal
    prev_balance = balance_after(principal, rate, years - 1)
    return prev_balance + prev_balance * rate // 100


def history(principal, rate, years):
    if years == 0:
        return [principal]
    prev_history = history(principal, rate, years - 1)
    prev_balance = prev_history[-1]
    prev_history.append(prev_balance + prev_balance * rate // 100)
    return prev_history


if __name__ == "__main__":
    print("Gửi 10.000.000đ, lãi 6%/năm, sau 1 năm:", balance_after(10000000, 6, 1))
    print("Gửi 10.000.000đ, lãi 6%/năm, sau 3 năm:", balance_after(10000000, 6, 3))
    print("Lịch sử 3 năm:", history(10000000, 6, 3))
    print("Rút ngay trong năm đầu (0 năm):", balance_after(10000000, 6, 0))
