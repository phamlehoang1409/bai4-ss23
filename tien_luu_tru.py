def build_prefix(nightly):
    prefix = [0]
    total = 0
    for price in nightly:
        total += price
        prefix.append(total)
    return prefix


def stay_total(prefix, checkin, checkout):
    return prefix[checkout] - prefix[checkin]


def report(nightly, checkin, checkout):
    prefix = build_prefix(nightly)
    nights = checkout - checkin
    return f"Nhận {checkin}, trả {checkout}: {nights} đêm, {stay_total(prefix, checkin, checkout)} nghìn đồng"


if __name__ == "__main__":
    nightly = [800, 800, 950, 1200, 1200, 800, 750]
    for checkin, checkout in [(2, 5), (5, 6), (0, 1), (0, 7)]:
        print(report(nightly, checkin, checkout))
