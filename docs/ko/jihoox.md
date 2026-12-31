# Jihoox에서 Jterm 사용하기

Jihoox 데스크톱 이미지를 부팅하고 `jihoox>` 프롬프트에
`jihoox.jterm_ko()`를 입력하면 바로 한국어 터미널이 열립니다.
영어로 실행하려면 `jihoox.jterm()`을 입력하세요. 프롬프트에서 SDK를 자동으로 불러옵니다.

다른 앱과 함께 사용하려면 `jihoox.gui_ko()`로 JWC를 시작하세요.
**Ctrl+G**를 누른 뒤 손을 떼고 **Enter**를 누르면 Jterm이 열립니다.

## Jihoop을 대화형으로 실행하기

`jihoop>` 프롬프트에 다음 내용을 한 줄씩 입력하세요.

```text
:help
let six = 6
six * six + six
println("안녕하세요, Jihoox!")
fn twice(n: i64) -> i64 { n * 2 }
twice(21)
```

두 계산 결과가 모두 `42`입니다. JWC에서 **Ctrl+G**를 누른 뒤 **M**을 눌러
창을 최대화하세요. `six * 7`을 입력하면 창 크기를 바꿔도 앞서 선언한 값을
그대로 쓸 수 있습니다. `:quit`을 입력하면 세션이 끝납니다.

![Jihoox의 Jterm에서 Jihoop 도움말을 읽고 한글을 출력한 뒤 함수 호출 결과를 확인하는 화면](@/jihoox.ko.png)

## 실행할 프로그램 선택하기

`jihoox>`에서 아래 호출을 한 줄씩 실행해 보세요. 첫 줄은 한국어 Jsh를 엽니다.
`exit`로 Jihoox에 돌아온 뒤 두 번째 줄을 실행하세요. Enter나 Esc를 누를 때까지
컴파일러의 도움말이 표시됩니다.

```jihoop
jihoox.launch("/bin/jterm", ["--ko", "--no-hold", "--", "/bin/jsh", "--ko"])
jihoox.launch("/bin/jterm", ["--", "/bin/jihoop", "--help"])
```

배열에 든 문자열 하나가 인수 하나입니다.
Jterm은 `[--ko|--en] [--hold|--no-hold] [-- PROGRAM [ARG ...]]`
형태로 인수를 받습니다. 실행 파일 앞에 `--` 또는 `-e`를 넣으면 그 뒤의
인수를 그대로 넘깁니다. 기본 프로그램은 `/bin/jihoop repl`입니다.
프로그램을 지정하면 종료 후에도 Enter나 Esc를 누를 때까지 마지막 출력과
종료 코드를 표시합니다. 대화형 셸을 나가자마자 창을 닫으려면 `--no-hold`를,
기본 실행기가 끝난 후에도 출력을 읽으려면 `--hold`를 사용하세요.
Jterm은 마지막 출력까지 읽은 뒤 자식 프로세스의 종료 코드를 반환합니다.

## 입력과 이전 출력

| 동작 | 키 또는 마우스 |
| --- | --- |
| 영문과 한글 두벌식 전환 | Ctrl+Shift+K 또는 EN / 한 버튼 |
| 글자 범위, 단어, 화면에서 줄바꿈된 한 줄 선택 | 드래그, 두 번 클릭, 세 번 클릭 |
| 같은 창에서 복사와 붙여넣기 | Ctrl+Shift+C, Ctrl+Shift+V 또는 도구 모음 |
| 이전 출력 읽기 | 휠, 스크롤바 드래그 또는 Shift+Page Up / Page Down |
| 맨 처음 또는 최신 출력으로 이동 | Shift+Home, Shift+End |
| 창 닫기 요청 | Ctrl+Shift+Q 또는 닫기 버튼 |

`--ko`로 시작해도 처음에는 영문이 입력됩니다. 밑줄이 있는 글자는 조합 중입니다.
Backspace로 마지막 키를 지우고 Esc로 조합을 취소할 수 있습니다.
완성한 음절은 한 번만 프로그램에 전달됩니다. 프로그램 실행 중 창을 닫으면
확인 창이 뜹니다. Esc를 누르면 계속 실행하고 Enter를 누르면 프로세스 그룹을 종료합니다.

Jihoop과 Jsh가 키를 직접 읽는 동안에는 Ctrl+C와 Ctrl+D도 그대로 전달합니다.
프로그램이 한 줄 입력을 기다리면 창 아래에 입력란이 나타납니다.
방향키, Home, End, Delete, Backspace로 편집하고 Enter로 전송하세요.
Ctrl+D는 남은 글자를 보낸 뒤 입력을 닫습니다. Ctrl+C는 프로세스 그룹을 종료합니다.
입력란에는 UTF-8 기준 최대 4,096바이트를 쓸 수 있고 한 번에 한 줄만 붙여넣을 수 있습니다.

## 제한과 서비스 권한

Jterm 창마다 전용 Jihoox 콘솔이 하나씩 있습니다. 입력은 최대 128 KiB까지
순서대로 보관하고 한 번에 쓰지 못한 바이트는 다시 보냅니다. 표준 출력과
표준 오류는 프로그램이 쓴 순서로 읽습니다. 창 안의 클립보드는 64 KiB까지 담습니다.
VT 격자는 최대 256열, 화면에 보이는 128행을 포함해 총 384행을 보관합니다.
터미널로 직접 전송된 이미지는 첫 프레임을 표시합니다. 전송 크기는 1 MiB,
디코딩한 이미지는 262,144픽셀, 이미지 캐시는 2 MiB까지입니다.
Linux 빌드에서는 다른 앱과의 클립보드 공유, 검색, 애니메이션 재생도 지원합니다.

Jterm은 Jihoox의 창과 세션 API, CPU로 그리는 화면과 고리 글꼴을 사용합니다.
데스크톱에 포함된 JWC와 Jterm은 게스트 안에서 컴파일러를 실행할 수 있도록
콘솔, 파일, 시계, 스레드, 작업 서비스를 요청합니다. 자식 프로세스는 부모가
허가받은 서비스만 요청할 수 있습니다.

## 호스트에서 빌드와 테스트

Jihoop 0.30.0 이상과 `jihoox.session.waiting`을 제공하는 Jihoox 소스 트리를
준비하세요. jterm 저장소에서 다음 명령을 실행합니다.

```sh
(cd ../jihoox && jihoop build sdk --offline)
jihoop fetch --locked
export JIHOOP_LIB="$PWD/../jihoox/out/sdk/lib"
jihoop build jihoox --offline -O3
jihoop test --offline jihoox
```

JX64 실행 파일은 `out/jihoox/jterm`에 생깁니다. 데스크톱 이미지에는
`/bin/jterm`, `/bin/jihoop`, `/bin/jsh`와 `/assets/gui`의 글꼴이 들어 있습니다.
호스트 테스트는 별도의 메모리 화면에 바뀐 영역만 옮긴 다음 전체를 다시 그린
결과와 픽셀 단위로 대조합니다.
