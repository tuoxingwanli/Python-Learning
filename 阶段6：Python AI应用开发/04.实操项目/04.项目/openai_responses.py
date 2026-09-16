import os
import time
from openai import OpenAI

def generate_text(prompt: str) -> str:
    client = OpenAI() # 默认从OPENAI_API_KEY读取，不把密钥写入代码
    started = time.perf_counter()
    response = client.responses.create(
        model=os.environ["OPENAI_MODEL"],
        input=prompt,
        max_output_tokens=500,
        store=False,
    )
    elapse_ms = (time.perf_counter() - started) * 1000
    if response.status != "completed":
        raise RuntimeError(f"模型响应未完成：{response.status}")
    if not response.output_text.strip():
        raise RuntimeError("模型未返回文本")
    print({"event": "llm_completed", "latency_ms":round(elapse_ms, 2)})
    return response.output_text