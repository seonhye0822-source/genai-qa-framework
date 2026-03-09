from llm_client import ask_llm
from pathlib import Path

# ---------------------------------------------------------
# 프로젝트 루트 경로 찾기
# ---------------------------------------------------------

# __file__ : 현재 실행 중인 파일의 경로
# resolve() : 절대경로로 변환
# parent : 상위 폴더
#
# scripts/generate_testcases.py
#           ↑ parent
# genai-qa-framework (프로젝트 루트)
#
BASE_DIR = Path(__file__).resolve().parent.parent
feature = "login"

# ---------------------------------------------------------
# 각 파일 경로 설정
# ---------------------------------------------------------

# 테스트케이스 생성 프롬프트 파일
PROMPT_PATH = BASE_DIR / "prompts" / "testcase_prompt.md"

# 요구사항 파일
REQUIREMENT_PATH = BASE_DIR / "requirements" / "login_requirement.md"

# 생성된 테스트케이스를 저장할 파일
OUTPUT_PATH = BASE_DIR / "generated" / "generated_testcases_login.md"

# ---------------------------------------------------------
# 파일을 읽는 함수
# ---------------------------------------------------------
def read_file(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

# ---------------------------------------------------------
# 파일을 저장하는 함수
# ---------------------------------------------------------
def write_text(path: Path, content: str) -> None:
    """
    문자열 내용을 파일로 저장합니다.
    
    path: 저장할 파일 경로
    content: 저장할 문자열
    """
    # parent = 상위 폴더
    # mkdir = 폴더 생성
    # parents=True = 상위 폴더가 없으면 같이 생성
    # exist_ok=True = 이미 있어도 에러 안 발생
    path.parent.mkdir(parents=True, exist_ok=True)

    # 파일에 텍스트 저장
    path.write_text(content, encoding="utf-8")


# 프롬프트 템플릿 읽기
prompt_template = read_file("prompts/testcase_prompt.md")

# 요구사항 읽기
requirement_text = read_file("requirements/login_requirement.md")

# 템플릿에 요구사항 삽입
prompt = prompt_template.replace("{requirement_text}", requirement_text)

# LLM 호출
response = ask_llm(prompt)

write_text(OUTPUT_PATH, response)

# requirement_path = f"requirements/{feature}_requirement.md"
# output_path = f"generated/generated_testcases_{feature}.md"

# # 템플릿에 요구사항 삽입
# prompt = prompt_template.replace("{requirement_text}", requirement_text)

# # LLM 호출
# response = ask_llm(prompt)

# print(response)
# print(response)