"""Chọn tải trọng xe nhỏ nhất để chở hết kiện theo thứ tự tuyến trong số chuyến cho phép (GHN)."""


def trips_needed(weights, capacity):
    """Số chuyến khi xếp kiện lần lượt, đầy thì sang chuyến mới; mọi kiện phải không nặng hơn capacity."""
    # raise NotImplementedError
    if not weights:
        return 0
    trips = 1
    current = 0 
    for w in weights:
        if current + w > capacity:
            trips += 1
            current = w 
        else:
            current += w 
    return trips


def min_capacity(weights, max_trips):
    """(tải trọng nhỏ nhất chở hết trong tối đa max_trips chuyến, số lần gọi trips_needed); dữ liệu sai trả thông báo."""
    # raise NotImplementedError
    if not weights:
        return "Không có kiện"
    if max_trips <= 0:
        return f"Số chuyến không hợp lệ: {max_trips}"
    for w in weights:
        if w <= 0:
            return f"Khối lượng không hợp lệ: {w}"

    lo = max(weights)
    hi = sum(weights)
    ans = hi
    checks = 0

    while lo <= hi:
        mid = (lo + hi) // 2
        checks += 1
        if trips_needed(weights, mid) <= max_trips:
            ans = mid
            hi = mid - 1
        else:
            lo = mid + 1

    return ans, checks


def plan(weights, capacity):
    """List các chuyến (mỗi chuyến là list khối lượng) khi xếp lần lượt với tải trọng capacity."""
    # raise NotImplementedError
    if not weights:
        return []
    result = []
    trip = []
    current = 0
    for w in weights:
        if current + w > capacity:
            result.append(trip)
            trip = [w]
            current = w
        else:
            trip.append(w)
            current += w
    result.append(trip)
    return result


if __name__ == "__main__":
    weights = [12, 7, 30, 8, 15, 22, 5, 9]
    for max_trips in [3, 1, 8, 10]:
        print(max_trips, "chuyến ->", min_capacity(weights, max_trips))
    capacity, _ = min_capacity(weights, 3)
    print("Kế hoạch:", plan(weights, capacity))
    print(min_capacity([], 3), "|", min_capacity(weights, 0), "|", min_capacity([5, 0, 7], 2))
