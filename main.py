from agents.quote_agent import QuoteAgent

def main():
    print("=" * 60)
    print("           🎉 欢迎使用语录随机生成智能体 🎉")
    print("=" * 60)
    
    quote_agent = QuoteAgent()
    print(f"已加载 {quote_agent.get_quote_count()} 条励志语录")
    print("=" * 60)
    
    while True:
        print("\n请选择操作:")
        print("1. 获取随机语录")
        print("2. 查看所有语录")
        print("3. 退出")
        
        choice = input("\n请输入选择 (1/2/3): ").strip()
        
        if choice == '1':
            print("\n正在生成随机语录...")
            print(quote_agent.generate_reply())
        
        elif choice == '2':
            print("\n📚 所有语录列表:")
            print("-" * 60)
            quotes = quote_agent.get_all_quotes()
            for i, quote in enumerate(quotes, 1):
                print(f"\n{i}. {quote['text']}")
                print(f"   —— {quote['author']}")
            print("\n" + "-" * 60)
        
        elif choice == '3':
            print("\n✨ 感谢使用语录助手，再见！")
            break
        
        else:
            print("❌ 无效选择，请重新输入")

if __name__ == "__main__":
    main()
