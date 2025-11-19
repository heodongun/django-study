# Django Learning Portal

처음 Django를 배우는 사람이 프로젝트 중심으로 기초부터 심화까지 따라갈 수 있도록 구성된 예제입니다. `core`, `accounts`, `blog`, `workshops`, `learning_api` 다섯 개의 앱이 난이도별 학습 컨텐츠를 제공합니다.

## 구성 개요

| 앱 | 주요 개념 | 익히는 기능 |
| --- | --- | --- |
| `core` | Django 기본 흐름 | URL ↔ View ↔ Template, ModelForm, 로그인 필수 CBV |
| `accounts` | 사용자 인증 | Custom User Model, UserAdmin, Dashboard, Login/Logout |
| `blog` | CRUD 패턴 | Generic CBV, 검색, 다대일 관계, slug, 관리자 커스터마이징 |
| `workshops` | 심화 도메인 | 다대다 관계 모델링, Signal, Service Layer, Management Command |
| `learning_api` | 가벼운 API | `JsonResponse`, 데이터 집계, URL 네임스페이스 |

```
learning_portal/
├── accounts/        # Custom User, 인증 뷰
├── blog/            # CRUD 실습
├── core/            # 홈 + 학습 노트
├── learning_api/    # JsonResponse 기반 API
├── workshops/       # 시그널/서비스/커맨드
├── templates/       # 전역 base.html
├── static/          # 최소 스타일
├── manage.py
└── requirements.txt
```

## 빠른 시작

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser  # 관리자 접속용
python manage.py seed_demo        # 학습용 더미 데이터
python manage.py runserver
```

`http://127.0.0.1:8000/` 접속 후 README 아래 학습 가이드를 순서대로 진행합니다.

## 학습 미션 가이드

### 1. 기초 (core 앱)
1. `core/urls.py`를 열고 URL ↔ CBV 연결 방식을 익혀보세요.
2. `core/views.py`에서 `TemplateView`, `ListView`, `CreateView`의 공통 구조와 `get_context_data`, `form_valid` 오버라이딩을 따라 해보세요.
3. `StudyNote` 모델과 `StudyNoteForm`을 참고하여 Model ↔ Form 매핑, `slugify(..., allow_unicode=True)` 사용 이유를 정리해보세요.
4. `core/tests.py` 실행으로 로그인 필요 뷰의 테스트 패턴을 확인하세요.

✅ 목표: MTV 패턴과 CBV 기초, 로그인 요구 흐름 이해.

### 2. 중급 (accounts, blog)
1. `accounts/models.User`가 `AbstractUser`를 어떻게 확장하는지, `settings.AUTH_USER_MODEL` 변경 후 마이그레이션 과정을 직접 실행합니다.
2. `accounts/admin.py`에서 UserAdmin 필드를 커스터마이징하며 관리자 페이지 확장 방법을 학습합니다.
3. `accounts/views.py`의 `CreateView`에서 `login(self.request, self.object)`로 회원가입 직후 로그인시키는 패턴을 익힙니다.
4. `blog/models.Post` + `blog/forms.PostForm` + `blog/views`를 통해 CRUD 전 과정을 확인하고, 검색 쿼리(`Q` 객체), 페이징 옵션을 수정해 봅니다.
5. `blog/templates`에서 템플릿 상속 + 폼 렌더링 + 메시지 출력을 한 번씩 수정해보세요.

✅ 목표: Custom User, Form/CBV 조합, 관리자 확장, CRUD 흐름 숙달.

### 3. 심화 (workshops, learning_api)
1. `workshops/models.py`를 열어 `Workshop ↔ Lesson ↔ Enrollment ↔ LessonProgress` 관계도를 그려보세요.
2. `workshops/services.calculate_progress`와 `workshops/signals.update_enrollment_progress`를 통해 서비스 레이어 + 시그널 조합을 이해합니다.
3. `workshops/views`에서 `View`를 상속해 `post` 메서드를 오버라이드하는 패턴과 `messages` 사용법을 확인합니다.
4. `workshops/management/commands/seed_demo.py`를 수정해 자신만의 더미 데이터를 만들어보세요.
5. `learning_api/views.py`를 확장하여 JSON을 리턴하는 뷰를 하나 더 만들어보고, 프론트엔드 없이 API 응답을 확인합니다.

✅ 목표: 시그널, 서비스, 커맨드, 단순 API까지 프로젝트에 녹이는 방법 이해.

## API 살펴보기

| Endpoint | 설명 |
| --- | --- |
| `GET /api/workshops/` | 워크숍 목록 + 레슨 수 |
| `GET /api/stats/` | 게시글/노트/워크숍 개수 집계 |

`curl http://127.0.0.1:8000/api/stats/` 처럼 호출해 JSON 응답 구조를 확인하세요.

## 테스트 실행

```
python manage.py test
```

테스트에서는
- `StudyNote`의 slug 생성 & 로그인 요구 (`core/tests.py`)
- 공개 포스트 목록 노출 (`blog/tests.py`)
- 레슨 완료 시 시그널을 통한 진행률 계산 (`workshops/tests.py`)

을 검증합니다. 필요 시 자신만의 테스트를 추가하고 `pytest` 등 다른 툴로 확장해보세요.

## 다음 단계 아이디어

1. **배포 연습**: `settings.py`를 `settings/base.py`, `settings/local.py`로 분리하고 `DJANGO_SETTINGS_MODULE`을 바꿔 실행해보세요.
2. **API 확장**: Django REST Framework(DRF)를 추가해 `learning_api`를 DRF ViewSet으로 재작성해보세요.
3. **비동기 작업**: Celery + Redis를 붙여 워크숍 등록 시 메일 발송을 비동기로 처리해보세요.
4. **테스트 고도화**: `pytest-django`를 사용하고 coverage 보고서를 만들어 현재 학습 진척도를 수치화해보세요.

이 프로젝트를 마음껏 변형하며 자신의 학습 노트를 채워나가면 Django 전반을 자연스럽게 체득할 수 있습니다. 즐거운 학습 되세요! 🚀
