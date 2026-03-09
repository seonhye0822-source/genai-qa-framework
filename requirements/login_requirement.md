# Feature Name
Login

# Feature Overview
사용자는 이메일과 비밀번호로 로그인할 수 있다.

# Actor
일반 사용자

# Preconditions
- 사용자는 계정을 가지고 있어야 한다.

# Functional Requirements

FR-1  
사용자는 이메일과 비밀번호를 입력해 로그인할 수 있다.

FR-2  
로그인 실패 시 오류 메시지를 표시한다.

FR-3  
비밀번호 5회 실패 시 계정을 잠금 처리한다.

# Input Data

| Field | Type | Required |
|------|------|------|
| email | string | yes |
| password | string | yes |

# Business Rules

BR-1  
비밀번호 실패 횟수는 계정 단위로 관리된다.

BR-2  
5회 실패 시 계정 잠금 처리한다.

# Error Handling

| Scenario | Expected Behavior |
|------|------|
| 비밀번호 오류 | 로그인 실패 메시지 |
| 계정 잠금 | 로그인 불가 메시지 |

# Open Questions

- 잠금 해제 정책 미정