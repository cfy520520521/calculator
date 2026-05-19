import time
from datetime import datetime, timedelta

class Color:
    RESET = '\033[0m'
    RED = '\033[31m'
    GREEN = '\033[32m'
    YELLOW = '\033[33m'
    BLUE = '\033[34m'
    MAGENTA = '\033[35m'
    CYAN = '\033[36m'
    WHITE = '\033[37m'
    BOLD = '\033[1m'

class CountdownAgent:
    def __init__(self):
        self.name = "考试倒计时助手"
        self.exam_datetime = None
        self.target_name = "考试"
        self.use_color = True
    
    def set_exam_date(self, year, month, day, hour=9, minute=0, second=0):
        try:
            self.exam_datetime = datetime(year, month, day, hour, minute, second)
            return True
        except ValueError:
            return False
    
    def set_target_name(self, name):
        self.target_name = name
    
    def get_time_remaining(self):
        if self.exam_datetime is None:
            return None
        
        now = datetime.now()
        if now >= self.exam_datetime:
            return timedelta(seconds=0)
        
        return self.exam_datetime - now
    
    def format_time(self, td):
        days = td.days
        hours, remainder = divmod(td.seconds, 3600)
        minutes, seconds = divmod(remainder, 60)
        
        return {
            'days': days,
            'hours': hours,
            'minutes': minutes,
            'seconds': seconds
        }
    
    def get_beautiful_output(self):
        remaining = self.get_time_remaining()
        
        if remaining is None:
            return "请先设置考试日期！"
        
        if remaining.total_seconds() <= 0:
            return self._get_completed_output()
        
        time_data = self.format_time(remaining)
        return self._get_countdown_output(time_data)
    
    def _get_countdown_output(self, time_data):
        C = Color if self.use_color else type('NoColor', (), {k: '' for k in dir(Color) if not k.startswith('_')})
        
        output = "\n"
        output += f"{C.CYAN}{'='*60}{C.RESET}\n"
        output += f"{C.GREEN}                    📅 考试倒计时                    {C.RESET}\n"
        output += f"{C.CYAN}{'='*60}{C.RESET}\n"
        output += f"{C.YELLOW}  目标: {C.MAGENTA}{self.target_name:<15s}{C.RESET}\n"
        output += f"{C.YELLOW}  日期: {C.WHITE}{self.exam_datetime.strftime('%Y年%m月%d日 %H:%M')}{C.RESET}\n"
        output += f"{C.CYAN}{'-'*60}{C.RESET}\n"
        output += "\n"
        output += f"{C.GREEN}       ⏳ 距离考试还有: {C.RESET}\n"
        output += "\n"
        output += f"{C.BOLD}{C.MAGENTA}        📆  {C.WHITE}{time_data['days']:>3} 天 {C.RESET}"
        output += f"{C.BOLD}{C.BLUE}        ⏰  {C.WHITE}{time_data['hours']:02}:{time_data['minutes']:02}:{time_data['seconds']:02}{C.RESET}\n"
        output += "\n"
        
        progress = self._calculate_progress()
        progress_color = C.GREEN if progress < 50 else C.YELLOW if progress < 80 else C.RED
        output += f"{progress_color}{self._get_progress_bar(progress)}{C.RESET}\n"
        output += f"{C.CYAN}{'='*60}{C.RESET}\n"
        
        return output
    
    def _get_completed_output(self):
        C = Color if self.use_color else type('NoColor', (), {k: '' for k in dir(Color) if not k.startswith('_')})
        
        output = "\n"
        output += f"{C.GREEN}{'='*60}{C.RESET}\n"
        output += f"{C.GREEN}{C.BOLD}                   🎉 考试已开始！                    {C.RESET}\n"
        output += f"{C.GREEN}{'='*60}{C.RESET}\n"
        output += f"{C.YELLOW}  🎯 {C.MAGENTA}{self.target_name}{C.RESET}{C.YELLOW} 已于 {C.WHITE}{self.exam_datetime.strftime('%Y年%m月%d日 %H:%M')}{C.RESET}{C.YELLOW} 开始！{C.RESET}\n"
        output += f"{C.GREEN}{'='*60}{C.RESET}\n"
        output += f"{C.GREEN}                   💪 加油！相信自己！                {C.RESET}\n"
        output += f"{C.GREEN}{'='*60}{C.RESET}\n"
        
        return output
    
    def _calculate_progress(self):
        if self.exam_datetime is None:
            return 0
        
        now = datetime.now()
        diff = self.exam_datetime - now
        
        if diff.total_seconds() <= 0:
            return 100
        
        return int((1 - diff.total_seconds() / (30 * 24 * 3600)) * 100)
    
    def _get_progress_bar(self, progress):
        filled = int(progress / 5)
        empty = 20 - filled
        return "         [" + "█" * filled + "░" * empty + f"] {progress}%"
    
    def start_countdown(self):
        if self.exam_datetime is None:
            print("请先设置考试日期！")
            return
        
        try:
            while True:
                print("\033c", end="")  
                print(self.get_beautiful_output())
                time.sleep(1)
                
                remaining = self.get_time_remaining()
                if remaining is not None and remaining.total_seconds() <= 0:
                    break
        except KeyboardInterrupt:
            print("\n\n⏹️ 倒计时已停止")
