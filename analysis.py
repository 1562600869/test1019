from datetime import datetime, timedelta
from storage import get_tank, get_tank_tests, add_test, list_tanks


REFERENCE_RANGES = {
    "ph": (8.1, 8.4),
    "calcium": (400, 450),
    "alkalinity": (8, 12)
}

VALID_RANGES = {
    "ph": (6, 9)
}

PARAM_NAMES = {
    "salinity": "盐度",
    "ph": "pH",
    "ammonia": "氨",
    "nitrite": "亚硝酸盐",
    "nitrate": "硝酸盐",
    "calcium": "钙",
    "alkalinity": "碱度",
    "magnesium": "镁"
}


def record_test(tank_id, date, **kwargs):
    tank = get_tank(tank_id)
    if not tank:
        raise ValueError(f"未找到 ID 为 {tank_id} 的鱼缸")
    
    for param, (min_val, max_val) in VALID_RANGES.items():
        if param in kwargs:
            value = kwargs[param]
            param_name = PARAM_NAMES.get(param, param)
            if value < min_val or value > max_val:
                raise ValueError(f"{param_name} 必须在 {min_val} 到 {max_val} 之间")
    
    test_data = {
        "tank_id": tank_id,
        "date": date,
        **kwargs
    }
    add_test(test_data)
    print(f"水质记录已添加到 [{tank_id}] {date}")
    for param, value in kwargs.items():
        print(f"  {PARAM_NAMES.get(param, param)}: {value}")


def check_alert(tank_id):
    tank = get_tank(tank_id)
    if not tank:
        raise ValueError(f"未找到 ID 为 {tank_id} 的鱼缸")
    
    tests = get_tank_tests(tank_id)
    if not tests:
        print(f"[{tank_id}] {tank['name']} 暂无水质记录")
        return
    
    latest_test = tests[0]
    print(f"[{tank_id}] {tank['name']} 最近一次检测: {latest_test['date']}")
    print("-" * 40)
    
    has_alert = False
    for param, (min_val, max_val) in REFERENCE_RANGES.items():
        if param in latest_test:
            value = latest_test[param]
            param_name = PARAM_NAMES.get(param, param)
            if value < min_val or value > max_val:
                has_alert = True
                status = "⚠️  异常"
                print(f"  {param_name}: {value} (参考范围: {min_val}-{max_val}) {status}")
            else:
                print(f"  {param_name}: {value} (参考范围: {min_val}-{max_val}) ✓ 正常")
    
    if not has_alert:
        print("所有参数均在正常范围内 ✓")


def show_trend(tank_id, param):
    tank = get_tank(tank_id)
    if not tank:
        raise ValueError(f"未找到 ID 为 {tank_id} 的鱼缸")
    
    tests = get_tank_tests(tank_id)
    if not tests:
        print(f"[{tank_id}] {tank['name']} 暂无水质记录")
        return
    
    param_tests = [t for t in tests if param in t][:10]
    param_tests.reverse()
    
    if not param_tests:
        print(f"未找到 {PARAM_NAMES.get(param, param)} 的记录")
        return
    
    param_name = PARAM_NAMES.get(param, param)
    print(f"[{tank_id}] {tank['name']} 最近 {len(param_tests)} 次 {param_name} 变化趋势")
    print("-" * 50)
    
    values = [t[param] for t in param_tests]
    min_val = min(values)
    max_val = max(values)
    avg_val = sum(values) / len(values)
    
    for i, test in enumerate(param_tests, 1):
        value = test[param]
        bar_len = int((value - min_val) / (max_val - min_val + 0.001) * 20) if max_val != min_val else 10
        bar = "█" * max(1, bar_len)
        print(f"  {test['date']}: {value:>7.3f} {bar}")
    
    print("-" * 50)
    print(f"  最小值: {min_val}, 最大值: {max_val}, 平均值: {avg_val:.2f}")


def check_remind():
    tanks = list_tanks()
    if not tanks:
        print("暂无鱼缸")
        return
    
    today = datetime.now().date()
    need_remind = []
    
    for tank in tanks:
        tests = get_tank_tests(tank["id"])
        if not tests:
            need_remind.append((tank, None))
        else:
            last_date = datetime.strptime(tests[0]["date"], "%Y-%m-%d").date()
            days_passed = (today - last_date).days
            if days_passed > 7:
                need_remind.append((tank, days_passed))
    
    if not need_remind:
        print("所有鱼缸都在7天内有水质检测")
        return
    
    print("需要检测水质的鱼缸:")
    print("-" * 50)
    for tank, days_passed in need_remind:
        if days_passed is None:
            print(f"  [{tank['id']}] {tank['name']} - 从未测试")
        else:
            print(f"  [{tank['id']}] {tank['name']} - 已超过 {days_passed} 天未检测")
