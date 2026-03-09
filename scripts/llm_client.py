import os
from anthropic import Anthropic
from dotenv import load_dotenv #.env read lib

load_dotenv()

# Claude API 키 읽기
API_KEY = os.getenv("ANTHROPIC_API_KEY")

# 사용할 Claude 모델 이름
# 만약 .env에 MODEL_NAME이 없으면 기본값을 사용합니다.
MODEL = os.getenv("MODEL_NAME", "claude-3-5-sonnet-latest")

# API 키가 없으면 프로그램을 바로 중단합니다.
# API 키 없이 Claude API를 호출할 수 없기 때문입니다.
if not API_KEY:
    raise ValueError("ANTHROPIC_API_KEY 환경변수가 설정되지 않았습니다.")

# ---------------------------------------------------------
# Claude Client 생성
# ---------------------------------------------------------
# Anthropic 객체는 Claude API와 통신하는 역할을 합니다.
client = Anthropic(api_key=API_KEY)

def ask_llm(prompt: str) -> str:
    response = client.messages.create(
        model=MODEL,
        max_tokens=3000, # 최대 생성 토큰 수
        temperature=0.2, # 창의성 조절. 낮을수록 정확한 답변
        messages=[
            {"role": "user", "content": prompt}
        ],
    )

    parts = []
    for block in response.content:
        if(getattr(block, "type", "") == "text"): #text인 경우만
            parts.append(block.text)

    return "\n".join(parts).strip()