from agents.countdown_agent import CountdownAgent
from datetime import datetime, timedelta

def main():
    agent = CountdownAgent()
    
    test_date = datetime.now() + timedelta(days=30, hours=5, minutes=30)
    agent.set_exam_date(test_date.year, test_date.month, test_date.day, test_date.hour, test_date.minute)
    agent.set_target_name("高考")
    
    print("=" * 60)
    print("           🎯 考试倒计时小工具 - 演示模式 🎯")
    print("=" * 60)
    print("\n按 Ctrl+C 停止演示...\n")
    
    try:
        agent.start_countdown()
    except KeyboardInterrupt:
        print("\n\n⏹️ 演示结束")

if __name__ == "__main__":
    main()
