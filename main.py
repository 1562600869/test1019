import argparse
import sys
from datetime import datetime

from tank import create_tank, show_all_tanks
from analysis import record_test, check_alert, show_trend, check_remind


def main():
    parser = argparse.ArgumentParser(description="海水缸水质管理工具")
    subparsers = parser.add_subparsers(dest="command", help="可用命令")

    add_parser = subparsers.add_parser("add-tank", help="添加鱼缸")
    add_parser.add_argument("name", help="鱼缸名称")
    add_parser.add_argument("--liters", type=int, required=True, help="鱼缸容量(升)")
    add_parser.add_argument("--type", required=True, choices=["鱼缸", "珊瑚缸", "混养缸"], help="鱼缸类型")
    add_parser.add_argument("--system", required=True, choices=["柏林系统", "refugium", "DSB沙层"], help="过滤系统")

    test_parser = subparsers.add_parser("test", help="记录水质测试")
    test_parser.add_argument("tank_id", help="鱼缸ID")
    test_parser.add_argument("--date", default=datetime.now().strftime("%Y-%m-%d"), help="测试日期 (YYYY-MM-DD)")
    test_parser.add_argument("--salinity", type=float, help="盐度")
    test_parser.add_argument("--ph", type=float, help="pH值")
    test_parser.add_argument("--ammonia", type=float, help="氨")
    test_parser.add_argument("--nitrite", type=float, help="亚硝酸盐")
    test_parser.add_argument("--nitrate", type=float, help="硝酸盐")
    test_parser.add_argument("--calcium", type=float, help="钙")
    test_parser.add_argument("--alkalinity", type=float, help="碱度")
    test_parser.add_argument("--magnesium", type=float, help="镁")

    alert_parser = subparsers.add_parser("alert", help="检查水质警报")
    alert_parser.add_argument("tank_id", help="鱼缸ID")

    trend_parser = subparsers.add_parser("trend", help="查看参数变化趋势")
    trend_parser.add_argument("tank_id", help="鱼缸ID")
    trend_parser.add_argument("--param", required=True, help="参数名称 (salinity, ph, ammonia, nitrite, nitrate, calcium, alkalinity, magnesium)")

    subparsers.add_parser("remind", help="检查需要检测水质的鱼缸")

    subparsers.add_parser("list", help="列出所有鱼缸")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return

    try:
        if args.command == "add-tank":
            create_tank(args.name, args.liters, args.type, args.system)

        elif args.command == "test":
            params = {}
            if args.salinity is not None:
                params["salinity"] = args.salinity
            if args.ph is not None:
                params["ph"] = args.ph
            if args.ammonia is not None:
                params["ammonia"] = args.ammonia
            if args.nitrite is not None:
                params["nitrite"] = args.nitrite
            if args.nitrate is not None:
                params["nitrate"] = args.nitrate
            if args.calcium is not None:
                params["calcium"] = args.calcium
            if args.alkalinity is not None:
                params["alkalinity"] = args.alkalinity
            if args.magnesium is not None:
                params["magnesium"] = args.magnesium

            if not params:
                print("至少需要提供一个水质参数")
                return

            record_test(args.tank_id, args.date, **params)

        elif args.command == "alert":
            check_alert(args.tank_id)

        elif args.command == "trend":
            show_trend(args.tank_id, args.param)

        elif args.command == "remind":
            check_remind()

        elif args.command == "list":
            show_all_tanks()

    except Exception as e:
        print(f"错误: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
