
"""Báo cáo khách hàng thân thiết của gian hàng Shopee."""

def normalize(code):
    return code.strip().upper()


# Hàm 1: Sửa từ mã AI, vẫn sử dụng count()
def loyal_customers(buyers, min_orders):
    result = []
    for b in buyers:
        b = normalize(b)
        count = sum(1 for x in buyers if normalize(x) == b)
        if count >= min_orders and b not in result:
            result.append(b)
    result.sort()
    return result


def loyal_customers_fast(buyers, min_orders):
    counts = {}
    for b in buyers:
        b = normalize(b)
        counts[b] = counts.get(b, 0) + 1
    result = []
    for b, count in counts.items():
        if count >= min_orders:
            result.append(b)
    result.sort()
    return result


if __name__ == "__main__":
    buyers = ["KH09", "KH02", "KH09", "KH02"]
    min_orders = 1
    print("Danh sách đơn:", buyers)
    print("Hàm 1:", loyal_customers(buyers, min_orders))
    print("Hàm 2:", loyal_customers_fast(buyers, min_orders))
