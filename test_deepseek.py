import os
import sys
from dotenv import load_dotenv

load_dotenv()

from openai import OpenAI

deepseek_client = OpenAI(
    api_key=os.getenv('DEEPSEEK_API_KEY'),
    base_url="https://api.deepseek.com"
)

print("=" * 50)
print("DeepSeek API 测试")
print("=" * 50)

try:
    print("\n[1] 测试 API 连接...")
    response = deepseek_client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "user", "content": "Say 'Hello, DeepSeek is working!' in 5 words"}
        ],
        temperature=0.1
    )
    print(f"✅ API 连接成功!")
    print(f"   响应: {response.choices[0].message.content}")
except Exception as e:
    print(f"❌ API 调用失败: {e}")
    sys.exit(1)

try:
    print("\n[2] 测试技术分析调用...")
    prompt = """
    你是一个专业的加密货币交易分析师。请分析以下BTC/USDT数据并给出交易信号。

    当前价格: $85000
    RSI: 65
    MACD: bullish
    趋势: 上涨

    请用以下JSON格式回复：
    {
        "signal": "BUY|SELL|HOLD",
        "reason": "简要分析理由",
        "confidence": "HIGH|MEDIUM|LOW"
    }
    """
    response = deepseek_client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "system", "content": "您是一位专业的交易员。请严格遵循JSON格式要求。"},
            {"role": "user", "content": prompt}
        ],
        stream=False,
        temperature=0.1
    )
    print(f"✅ 技术分析调用成功!")
    print(f"   响应: {response.choices[0].message.content}")
except Exception as e:
    print(f"❌ 技术分析调用失败: {e}")

print("\n" + "=" * 50)
print("测试完成!")
print("=" * 50)
