import random

class QuoteAgent:
    QUOTES = [
        {
            "text": "生活不是等待风暴过去，而是学会在雨中翩翩起舞。",
            "author": "维维安·格林"
        },
        {
            "text": "成功的秘诀在于始终如一地坚持目标。",
            "author": "佚名"
        },
        {
            "text": "不要等待机会，而要创造机会。",
            "author": "林肯"
        },
        {
            "text": "人生最大的挑战是发现自己是谁，而第二大的挑战是对所发现的感到满意。",
            "author": "罗杰·塞尔夫"
        },
        {
            "text": "只有那些敢于相信自己内心深处有比现实更强大力量的人，才能改变世界。",
            "author": "乔布斯"
        },
        {
            "text": "成功不是将来才有的，而是从决定去做的那一刻起，持续累积而成。",
            "author": "俞敏洪"
        },
        {
            "text": "人生没有彩排，每一天都是现场直播。",
            "author": "佚名"
        },
        {
            "text": "生命中最美好的事物都是免费的：微笑、拥抱、朋友、爱和美好的回忆。",
            "author": "佚名"
        },
        {
            "text": "如果你想走到高处，就要使用自己的两条腿！不要让别人把你抬到高处；不要坐在别人的背上和头上。",
            "author": "尼采"
        },
        {
            "text": "每一个不曾起舞的日子，都是对生命的辜负。",
            "author": "尼采"
        },
        {
            "text": "世界上只有一种英雄主义，就是看清生活的真相之后依然热爱生活。",
            "author": "罗曼·罗兰"
        },
        {
            "text": "生活的理想，就是为了理想的生活。",
            "author": "张闻天"
        },
        {
            "text": "生命的意义在于付出，在于给予，而不是在于接受，也不是在于争取。",
            "author": "巴金"
        },
        {
            "text": "人生应该如蜡烛一样，从顶燃到底，一直都是光明的。",
            "author": "萧楚女"
        },
        {
            "text": "路是脚踏出来的，历史是人写出来的。人的每一步行动都在书写自己的历史。",
            "author": "吉鸿昌"
        }
    ]
    
    def __init__(self):
        self.name = "语录助手"
    
    def get_random_quote(self):
        return random.choice(self.QUOTES)
    
    def get_quote_by_index(self, index):
        if 0 <= index < len(self.QUOTES):
            return self.QUOTES[index]
        return None
    
    def get_all_quotes(self):
        return self.QUOTES
    
    def get_quote_count(self):
        return len(self.QUOTES)
    
    def format_quote(self, quote):
        border = "═" * 60
        line = "─" * 60
        
        output = f"\n{border}\n"
        output += "                    📖 今日语录 📖\n"
        output += f"{line}\n"
        output += f"  {quote['text']}\n"
        output += f"{line}\n"
        output += f"                    —— {quote['author']}\n"
        output += f"{border}\n"
        
        return output
    
    def generate_reply(self, message=None):
        quote = self.get_random_quote()
        return self.format_quote(quote)
