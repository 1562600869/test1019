from storage import generate_id, add_tank, get_tank, list_tanks


VALID_TYPES = ["鱼缸", "珊瑚缸", "混养缸"]
VALID_SYSTEMS = ["柏林系统", "refugium", "DSB沙层"]


def create_tank(name, liters, tank_type, system):
    if tank_type not in VALID_TYPES:
        raise ValueError(f"鱼缸类型必须是: {', '.join(VALID_TYPES)}")
    if system not in VALID_SYSTEMS:
        raise ValueError(f"系统类型必须是: {', '.join(VALID_SYSTEMS)}")
    
    tank = {
        "id": generate_id(),
        "name": name,
        "liters": liters,
        "type": tank_type,
        "system": system
    }
    tank_id = add_tank(tank)
    print(f"鱼缸添加成功！ID: {tank_id}, 名称: {name}")
    return tank_id


def show_tank(tank_id):
    tank = get_tank(tank_id)
    if not tank:
        print(f"未找到 ID 为 {tank_id} 的鱼缸")
        return
    print(f"鱼缸 ID: {tank['id']}")
    print(f"名称: {tank['name']}")
    print(f"容量: {tank['liters']}L")
    print(f"类型: {tank['type']}")
    print(f"系统: {tank['system']}")


def show_all_tanks():
    tanks = list_tanks()
    if not tanks:
        print("暂无鱼缸")
        return
    print("所有鱼缸:")
    for tank in tanks:
        print(f"  [{tank['id']}] {tank['name']} ({tank['liters']}L, {tank['type']}, {tank['system']})")
