from agents.countdown_agent import CountdownAgent
from datetime import datetime

def get_input(prompt, default=None):
    value = input(prompt).strip()
    if not value and default is not None:
        return default
    return value

def main():
    print("=" * 60)
    print("           🎯 考试倒计时小工具 🎯")
    print("=" * 60)
    
    agent = CountdownAgent()
    
    print("\n📅 请设置考试信息：")
    
    while True:
        try:
            year = int(get_input(f"年份 (默认: {datetime.now().year + 1}): ", datetime.now().year + 1))
            month = int(get_input("月份 (1-12): "))
            day = int(get_input("日期 (1-31): "))
            hour = int(get_input("小时 (0-23，默认9): ", 9))
            minute = int(get_input("分钟 (0-59，默认0): ", 0))
            
            if agent.set_exam_date(year, month, day, hour, minute):
                break
            else:
                print("❌ 无效的日期，请重新输入")
        except ValueError:
            print("❌ 输入格式错误，请输入数字")
    
    target_name = get_input("考试名称 (默认: 考试): ", "考试")
    agent.set_target_name(target_name)
    
    print("\n" + "=" * 60)
    print(f"✅ 已设置 {target_name} 于 {year}年{month}月{day}日 {hour}:{minute:02d}")
    print("=" * 60)
    
    print("\n按 Enter 键开始倒计时，按 Ctrl+C 停止...")
    input()
    
    agent.start_countdown()
    
    print("\n🎉 考试倒计时结束！祝你考试顺利！")

if __name__ == "__main__":
    main()
