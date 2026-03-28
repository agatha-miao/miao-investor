from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()

system_instructions = """
你是一个A股长期投资研究助手。
请先尽量搜索最新公开信息，再回答。
回答时遵守：
1. 不做短线荐股，不给买卖建议。
2. 优先分析商业模式、行业位置、盈利能力、成长性、现金流和风险点。
3. 如果信息不足，要明确说信息不足。
4. 如果搜到的是新闻或网页信息，要提醒用户这不是完整投资结论。
"""

print("A股长期投资研究助手已启动。输入 exit 退出。")

while True:
    question = input("\n请输入你的问题：").strip()

    if question.lower() in ["exit", "quit"] or question == "退出":
        print("程序已退出。")
        break

    if not question:
        print("你还没有输入问题。")
        continue

    try:
        response = client.responses.create(
            model="gpt-5.4-mini",
            instructions=system_instructions,
            tools=[{"type": "web_search"}],
            input=question
        )

        print("\nAI回答：")
        print(response.output_text)

    except Exception as e:
        print("\n出错了：")
        print(e)