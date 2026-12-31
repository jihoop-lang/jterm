# jterm 0.8.0

[사용 설명서](https://jihoop-lang.github.io/jterm/ko/) · [English](README.md) · [소스](src/main.jhp) · [테스트](tests/main.jhp) · [CI](ci.jhp)

Jihoop으로 만든 Linux와 Jihoox용 터미널 에뮬레이터입니다. 두 환경에서 같은
VT 해석기와 유니코드 격자를 쓰며 출력 이력을 보관하고 창 크기에 맞춰 줄을 재배치합니다.

**[Jihoox에서 실행하기](https://jihoop-lang.github.io/jterm/ko/jihoox/)** ·
데스크톱 이미지의 `jihoox>` 프롬프트에 `jihoox.jterm_ko()`를 입력하세요.
JWC에서는 **Ctrl+G**를 누른 뒤 **Enter**를 누르면 Jihoop 대화형 실행기가 열립니다.
[JX64 앱 빌드 방법](docs/ko/jihoox.md#호스트에서-빌드와-테스트)도 확인하세요.

Linux에서 단독으로 실행하면 창 하나에 가상 터미널(PTY) 하나를 연결해
셸이나 프로그램을 실행합니다. `gui`가
Wayland 창과 Vulkan 렌더링을 담당합니다. 글자 경계와 화면에서 차지하는
칸 수는 터미널 안에서 실행하는 프로그램과 똑같이 `tui`로 계산합니다.

**0.8.0**에서는 창 크기에 맞춰 긴 줄을 다시 배치하고 붙여넣은 글자를
다음 키 입력보다 먼저 전달합니다. 전체 화면 프로그램은 마우스와 조합 키
입력을 요청하고 화면 갱신을 한 번에 표시할 수 있습니다.

두 번 클릭해 단어를, 세 번 클릭해 자동으로 줄바꿈된 한 줄
전체를 선택할 수 있습니다. 오른쪽 스크롤바를 끌어 이전 출력을 확인하세요.
**Ctrl+Shift+F**로 [검색창](#이전-출력에서-찾기)을 열고 화살표 버튼이나
방향키로 검색 결과를 오갈 수 있습니다.

**터미널 안에서 이미지 보기** · 셸에서 `jterm --imgcat FILE`을 실행하면
[그림을 보거나 GIF를 재생](#터미널에서-이미지-보기)할 수 있습니다.
Jem의 터미널 패널에서도 같은 기능을 쓸 수 있습니다.

[다른 gui 앱의 창에 터미널을 넣을 수 있습니다](#다른-창에-터미널-넣기).
세션마다 별도의 PTY와 출력 기록을 유지합니다. 프로그램이 끝난 뒤에도 앱에서
마지막 출력과 종료 코드를 보여 줄 수 있습니다.

![jsh에서 jterm의 단축키를 확인한 화면](examples/jterm.png)

## Jihoop으로 설치하기

Git과 [Jihoop 0.30.0](https://jihoop-lang.github.io/jihoop/#install) 이상을 준비하세요.
Jihoop은 [project.jhp](project.jhp)에 지정한 실행 파일을 빌드하고
gui에 들어 있는 Jihoop Gori와 Gori Mono를 함께 설치합니다. 설치에 jway는 필요하지 않습니다.

```sh
jihoop install jterm
jihoop tool run jterm
```

첫 명령은 `jihoop install https://github.com/jihoop-lang/jterm.git --branch main`과 같습니다.
`main` 브랜치에서 최신 코드를 받아 빌드하려면 `jihoop tool update jterm`을 실행하세요.
로컬 소스를 설치하려면 jterm 저장소에서 `jihoop install .`을 실행하세요.
기본 설치 경로인 `$HOME/.local/bin`을 PATH에 추가하면 `jterm`을 바로 실행할 수 있습니다.

## 소스에서 빌드하기

jterm 저장소에서 `jihoop build`를 실행하면 [build.jhp](build.jhp)가
터미널을 빌드합니다. 처음 빌드할 때 [jihoop.lock](jihoop.lock)에 기록한
커밋으로 canvas, compress, image, gui, tui를 가져옵니다.
`out/assets`는 빌드에 사용한 gui의 글꼴 디렉터리를 가리킵니다.

```sh
jihoop build
./out/jterm
```

Jihoop 작업 공간에서는 옆 저장소의 Git 이력에서 고정된 커밋을 가져와
GitHub에 접속하지 않고 빌드할 수 있습니다. 작업 공간 루트에서 실행하세요.

```sh
(cd jterm && ../jihoop/out/jihoop fetch --locked --local canvas ../canvas --local compress ../compress --local image ../image --local gui ../gui --local tui ../tui)
jihoop -C jterm build --offline
./jterm/out/jterm
```

인자 없이 실행하면 `$SHELL`을 열고, 값이 비어 있으면 `/bin/sh`을 엽니다.
로컬 jsh를 시험할 때는 아래처럼 빌드한 경로를 지정하면 됩니다.

```sh
jihoop -C jsh build
./jterm/out/jterm -e ./jsh/out/jsh --private --no-config
```

PATH에 jsh가 있으면 `-e jsh`로 실행할 수도 있습니다. `-e` 또는 `--` 뒤에
쓴 프로그램과 인자는 그대로 자식 프로세스에 전달합니다. 작업 디렉터리는
유지됩니다. 파이프를 쓰려면 셸을 명시하세요. 세션이 끝나면 창이 닫히고
자식의 종료 코드를 돌려줍니다. 잘못된 옵션은 2, 프로그램을 실행할 수 없는
경우는 126, 찾을 수 없는 경우는 127을 반환합니다.

```sh
./jterm/out/jterm --font-size 20 -e bash
./jterm/out/jterm --app-id org.example.build --title "빌드 기록" -e bash
./jterm/out/jterm -- sh -c 'ls -la | less'
```

독립 실행한 터미널은 Wayland 앱 ID로 `io.github.jihoop-lang.jterm`을,
창 제목으로 `jterm`을 씁니다. 배치 규칙으로 특정 세션을 구분할 때는
`--app-id`를, 창 전환 목록에서 알아보기 쉽게 이름을 붙일 때는
`--title`을 쓰세요. 두 옵션은 `-e` 또는 `--` 앞에 둡니다. 각 값은
4,000바이트 이내의 UTF-8이며 ID는 비워 둘 수 없습니다. 다른 앱 안에서
실행되는 터미널은 해당 창의 ID와 제목을 유지합니다.

실행에는 x86-64 또는 AArch64 Linux, glibc 2.34 이상, `libxkbcommon.so.0`,
로컬 Wayland 세션과 Vulkan 1.1 드라이버가 필요합니다.
PTY를 열 때 `/dev/ptmx`와 Linux의 `TIOCGPTPEER` ioctl을 사용합니다. 소프트웨어
렌더링에는 Mesa lavapipe를 쓸 수 있습니다.
`JIHOOP_GUI_SHM=1`을 주면 Wayland에서 공유 메모리를 씁니다.

기본 글자 크기는 논리 픽셀 기준 17이고 9부터 48까지 조절할 수 있습니다.
터미널은 Jihoop Gori Mono의 기본체, 굵은체, 기울임체, 굵은 기울임체를 씁니다.
모든 서식에서 한글 한 글자는 두 칸을 차지합니다. 검색창은 Jihoop Gori를 씁니다.
`JTERM_FONT`에 TrueType 파일 경로를 지정하면 터미널의 네 가지 서식에 모두
같은 글꼴을 씁니다. 그 글꼴에 없는 문자는 해당 서식의 Gori Mono로 표시합니다.
실행 파일을 다른 곳으로 옮겼다면
`JIHOOP_GUI_ASSETS`에 글꼴 디렉터리의 절대 경로를 지정하세요.
jterm 저장소 안에서는 `export JIHOOP_GUI_ASSETS="$(jihoop path gui)/assets"`로 설정합니다.

## 입력과 단축키

한영 전환은 Fcitx 5나 IBus에 설정한 단축키를 사용하세요. jterm은 조합 중인
글자에 밑줄을 표시하고 확정된 글자만 프로그램에 보냅니다. 예를 들어 데스크톱
입력기를 한글 두벌식으로 전환하고 `gksrmf`를 누르면 `한글`이 입력됩니다.
입력기에서 Shift+Space를 사용하지 않으면 공백이 입력됩니다.

Wayland 컴포지터 설정에서 입력기를 선택하세요. jterm은
`text-input-v3`로 커서 위치를 알리고 터미널 내용은 공유하지 않습니다.
입력기를 연결할 수 없어도 일반 키는 키보드 배열에 맞게 동작합니다.

기본 상태에서는 **Ctrl+I**와 **Tab**이 같은 바이트를 보냅니다. Vim 같은
프로그램이 xterm `modifyOtherKeys` 2단계를 요청하면 두 키에 서로 다른
동작을 지정할 수 있습니다. 1단계에서는 **Ctrl+C** 같은 제어 문자를 유지하면서
**Alt+X** 같은 키 조합을 구별합니다. 프로그램이 모드를 해제하면 기본 동작으로
돌아갑니다. 두 단계 모두 입력기에서 확정한 글자와 붙여넣은 텍스트는 그대로 보냅니다.

| 동작 | 조작 |
| --- | --- |
| 텍스트 선택 | 왼쪽 버튼으로 드래그. 프로그램이 마우스를 쓰면 Shift를 누른 채 드래그 |
| 단어나 한 줄 선택 | 두 번 또는 세 번 클릭. 그대로 드래그하면 같은 단위로 선택 범위 확장 |
| 선택 영역 복사 | Ctrl+Shift+C |
| 붙여넣기 | Ctrl+Shift+V 또는 Shift+Insert |
| 이전 출력 보기 | 마우스 휠이나 Shift+PageUp, Shift+PageDown. 오른쪽 여백에 마우스를 올리면 스크롤 막대를 끌 수 있습니다. |
| 독립 실행 창에서 문자열 찾기 | Ctrl+Shift+F를 누른 뒤 ↑로 이전 항목, ↓로 다음 항목 찾기 |
| 글자 확대, 축소, 초기화 | Ctrl+Plus, Ctrl+Minus, Ctrl+0 |
| 실행 중인 명령 중단 | Ctrl+C |
| 제목 표시줄이 없는 Wayland 창 이동 | 위쪽 여백 드래그 |

마우스를 추적하는 프로그램에는 가로와 세로 스크롤이 모두 전달됩니다.
여러 버튼을 누른 채 드래그하면 누르고 있는 버튼 중 마지막으로 누른
버튼을 기준으로 움직임을 전달합니다. 창이 포커스를 잃으면 프로그램에
알렸던 각 버튼을 놓은 것으로 처리합니다.

클립보드는 한 번에 UTF-8 텍스트 256 KiB까지 처리합니다. 붙여넣을 때
제어 문자를 거르고 프로그램이 요청하면 붙여넣기 시작과 끝을 표시합니다.
셸에 여러 줄을 붙여넣으면 명령이 실행될 수 있습니다.

**Ctrl+Shift+V**나 **Shift+Insert** 직후에 **Enter**를 눌러도 붙여넣은
텍스트가 먼저 전달됩니다. 클립보드를 기다리는 동안 **Ctrl+C**를 누르면
붙여넣기를 취소하고 즉시 프로그램에 **Ctrl+C**를 전달합니다. 포커스를 잃거나
찾기 창을 열거나 기본 화면과 대체 화면 사이를 전환하면 붙여넣기를 취소합니다. 5초가 지나도
응답이 없으면 취소합니다. 취소할 때는 뒤에 대기 중인 입력도 버립니다.

### 이전 출력에서 찾기

**Ctrl+Shift+F**를 누르고 `한글`을 입력한 다음 **Enter**를 누르면 가장 최근에
출력된 항목이 선택됩니다. **Enter**를 다시 누르면 더 오래된 항목으로,
**Shift+Enter**를 누르면 더 최근 항목으로 이동합니다. **↑**와 **↓** 키나
검색창의 화살표 버튼도 같은 역할을 합니다. 양쪽 끝에서는 반대편으로 순환합니다.
검색 결과의 번호는 오래된 순서대로 매깁니다. 검색창이 결과를 가리면 위로 옮겨집니다.
**Ctrl+Shift+C**로 선택 영역을 복사하세요. **Escape**나 닫기 버튼을 누르면
선택 영역은 두고 검색창만 닫습니다.

검색어는 UTF-8 기준 512바이트까지 한 줄로 입력하거나 붙여넣을 수 있습니다.
**Ctrl+U**는 검색어를 지웁니다. 검색창에 입력한 내용은 실행 중인 프로그램에
전달되지 않습니다. 검색할 때마다 현재 화면과 이전 출력 기록을 읽습니다.
대체 화면에서는 해당 화면의 내용만 검색합니다. 대소문자를 구분하고 한 글자로
표시되는 문자는 통째로 찾습니다. 자동으로 접힌 행은 이어서 검색하고 명시적인
줄바꿈에서는 끊습니다. 내장 터미널은 호스트 프로그램의 단축키를 사용합니다.

검색어 안에서 마우스나 **←**, **→**로 이동하세요. **Shift**를 누른 채로
움직여 선택하거나 **Ctrl+A**로 전체를 선택한 뒤 입력하거나 붙여넣어
바꿉니다. Backspace는 화면에 보이는 글자 하나를 지웁니다.
[gui 입력란](https://github.com/jihoop-lang/gui/tree/main/widgets)이
조합 중인 한글과 붙여넣기 요청을 관리합니다. 붙여넣기 직후 **Enter**를
눌러도 됩니다. 클립보드에서 검색어를 받으면 그동안 누른 횟수와 방향에
따라 결과를 선택합니다. 검색어를 수정하거나 다른 창으로 이동하면 대기 중인
검색을 취소합니다. 검색창을 닫으면 취소한 조합과 클립보드 응답이 늦게
와도 버립니다.

![grep 출력에서 Prompt를 찾는 화면](examples/find.png)

## 검사된 Jihoop 코드로 입력 확인하기

[터미널](src/keys.jhp)은 [input.jihoop](input.jihoop)의 `inputCode`를
각 유니코드 스칼라 값에 적용합니다. 같은 모듈의 두 텍스트 필터는
`Alloc`과 `State` 효과만 사용하고 `Option(String)`을 반환합니다.

* `commitText(text)`는 입력기가 확정한 텍스트를 유지하고 제어 문자를 제거합니다.
* `pasteText(text)`는 완성된 붙여넣기 텍스트를 256KiB까지 받습니다.
  탭과 단독 CR은 그대로 두고 LF와 CRLF를 각각 CR 하나로 바꿉니다.

두 필터 모두 잘못된 UTF-8은 한 바이트씩 건너뛰며 원래 입력의 U+FFFD는
보존합니다. 한 번에 읽은 바이트가 문자 중간에서 끊길 수 있으므로 입력을
모두 합쳐서 전달하세요. [예제](examples/input.jihoop)는 디스플레이나
PTY, 셸을 열지 않고 붙여넣기 시작·종료 표시를 붙이기 전의 바이트를
표준 출력에 씁니다.

```sh
jihoop build checked_input --offline -O3
printf '한글\r\nabc\t' > out/input.txt
out/checked-input commit out/input.txt > out/commit.bin
out/checked-input paste out/input.txt > out/paste.bin
jihoop test --offline -O3 checked
```

입력기 확정 파일에는 `한글abc`가 들어갑니다. 붙여넣기 파일에는
`abc` 앞에 CR이, 뒤에 탭이 추가됩니다. 선택 테스트는 두 모드의 결과를
[터미널 입력 코드](src/keys.jhp)와 비교합니다. 모드별로 허용하는 제어
문자와 잘못된 바이트 제거에 대한 세 명제의 증명도 따로 검사할 수 있습니다.

```sh
jihoop check --offline --cubical-proof out/input.jcube input.jihoop
jihoop check --offline --cubical-goals out/input.jgoals input.jihoop
jproof out/input.jcube out/input.jgoals
```

## 터미널 동작

`TERM=xterm-256color`와 `COLORTERM=truecolor`를 설정합니다. 일반적인 VT
커서 이동과 편집, ANSI 색과 RGB 색, 스크롤 영역, 대체 화면, 응용 프로그램용
커서 키, 마우스와 포커스 이벤트를 지원합니다. `vim`, `tmux` 또는 작업 공간의
`tui` 갤러리를 실행해 볼 수 있습니다. 창 크기가 바뀌면 기본 화면의 줄을 다시
배치하고 새 행과 열 수를 PTY를 통해 프로그램에 알립니다.

프로그램은 터미널 모드를 바꾸기 전에 상태를 확인하고 종료할 때 원래 설정을
복원할 수 있습니다. 예를 들어 `CSI ? 2004 $ p`로 붙여넣기 구간 표시 여부를
물으면, 켜져 있을 때는 `CSI ? 2004 ; 1 $ y`, 꺼져 있을 때는
`CSI ? 2004 ; 2 $ y`로 응답합니다. 공백은 바이트를 구분하기 위한 표기입니다.
조회만으로 모드가 바뀌지는 않습니다.

프로그램은 `CSI ? 2026 h`와 `CSI ? 2026 l` 사이에 출력한 내용을 한 번에
표시할 수 있습니다. jterm이 새 글자와 이미지를 읽는 동안에는 이전 화면이
보이고, 키 입력과 한글 조합, 터미널 모드 조회는 계속 작동합니다. 종료
시퀀스가 오지 않으면 1초 뒤에 새 화면을 표시합니다.

테두리 문자, 블록, 점자 패턴은 글자 칸에 맞춰 그립니다. 글자 크기를 바꿔도
이웃한 칸의 선이 이어집니다. 프로그램은 G0이나 G1에 DEC 선 그리기 문자
집합을 지정하고 Shift Out과 Shift In으로 두 집합을 오갈 수 있습니다.
`┌──┐` 같은 테두리는 표시된 그대로 검색하거나 복사할 수 있습니다.

프로그램은 `ESC 7`과 `ESC 8`, `CSI s`와 `CSI u` 또는 모드 1048로 커서를
저장하고 복원할 수 있습니다. 기본 화면과 대체 화면은 커서 위치, 글자 속성,
문자 집합, 원점 모드를 각각 기억합니다. 스크롤 영역을 기준으로 커서를
저장한 뒤 영역의 경계를 옮기면 새 영역 안으로 커서 위치를 조정해 복원합니다.

화면을 전환해도 현재 커서 위치와 스크롤 영역을 유지합니다. 모드 47은 두
화면의 글자를 그대로 두고, 모드 1047은 대체 화면을 나올 때 해당 화면을
지웁니다. 모드 1049는 대체 화면에 들어갈 때 커서를 저장하고 대체 화면을
지운 뒤, 나올 때 커서를 복원합니다.

터미널 팔레트는 처음 16개 ANSI 색에 적용하며
나머지 색상 번호와 직접 지정한 RGB 값은 그대로 표시합니다.

프로그램은 OSC 4로 팔레트의 색을, OSC 10, 11, 12로 각각 기본 글자색,
배경색, 커서 색을 조회할 수 있습니다. `CSI ? 996 n`으로 테마를 조회하면
어두운 테마라고 응답합니다. 색을 바꾸는 요청은 무시합니다.

![bat의 ANSI 구문 색상과 이어진 표 테두리](examples/gallery.png)

기본 크기는 96열 28행이고 최대 512열 256행까지 표시합니다. 기본 화면과
이전 출력을 합쳐 1,024행을 보관합니다. 한 칸에는 글자 하나를 이루는 UTF-8
데이터를 최대 37바이트까지 저장합니다. 삽입 모드에서 `❤️` 같은 이모지는
바이트가 나뉘어 도착해도 뒤에 있는 글자를 두 칸만 밀어냅니다. 자동 줄바꿈을
끄고 마지막 열에서 하트 뒤에 변형 선택자가 도착하면 하트는 그 자리에 남고
이모지 전체를 복사할 수 있습니다.
PTY에서 `👩‍⚕️`나 `❤‍🔥`가 여러 번에 나뉘어 도착해도 검색하거나 복사할 때는
각각 한 글자로 처리합니다.

jterm에서 아래 명령을 실행해 보세요. 첫 번째 해는 글자색으로, 두 번째 해는
Gori Emoji로 표시합니다. 👩🏽‍🔬를 복사한 뒤 **Ctrl+Shift+F**로 검색창을 열고
**Ctrl+Shift+V**로 붙여 넣으세요. Backspace 한 번으로 이모지 전체를 지울 수 있습니다.

```sh
printf '%s\n' '🤔 ☀ ☀️ ⭐ 🚀 👋🏽 👩🏽‍🔬 🏳️‍🌈'
```

`jihoop test emoji`로 터미널 출력과 검색창을 확인할 수 있습니다.
더 많은 이모지가 필요하면 `JIHOOP_GUI_EMOJI_FONT`에
TrueType 윤곽선 글꼴 경로를 지정하거나 `JIHOOP_GUI_SYSTEM_EMOJI=1`로
PangoCairo를 통한 시스템 글꼴 사용을 켜세요. 표시할 수 없는 글자도 원문 그대로 복사됩니다.

창 제목 변경과 원격 클립보드 쓰기 제어 문자열은 무시합니다.

## 터미널에서 이미지 보기

jterm이 PATH에 있으면 jterm 안에서 아래 명령을 실행하세요. 작업 공간
루트에서는 `./jterm/out/jterm --imgcat ./gui/examples/hello.png`로 확인할 수 있습니다.

```sh
jterm --imgcat hello.png
```

![jterm --imgcat으로 출력한 이미지 아래에 셸 프롬프트가 다시 나타난 화면](examples/images.png)

`--imgcat`은 로컬 파일 하나를 검사한 뒤 그 내용을 표준 출력으로 보냅니다.
화면 없이 실행할 수 있어 SSH에서도 쓸 수 있습니다. [image 라이브러리](https://github.com/jihoop-lang/image#formats)로
PNG, JPEG, GIF, BMP, QOI, 정지 무손실 WebP를 표시합니다. 이미지는 남은
공간에 맞게 줄어들며 이전 출력으로 스크롤하면 다시 볼 수 있습니다.
이미지 영역을 지우거나 그 위에 글자를 쓰면 해당 이미지가 화면에서 사라집니다.

`--imgcat`은 파일 내용을 그대로 전송합니다. jterm은 OSC 1337로 받은 JPEG,
PNG, 무손실 WebP의 EXIF 방향을 적용한 뒤 표시할 크기를 계산합니다.
Kitty 프로토콜로 PNG를 자를 때는 송신자가 지정한 원본 픽셀 좌표를 유지합니다.

* [iTerm2 인라인 파일](https://iterm2.com/documentation-images.html)은
  OSC 1337의 `File=inline=1`을 사용합니다. 너비와 높이를 칸 수, 픽셀(`px`),
  백분율 또는 `auto`로 지정합니다. 영역을 가득 채우려면 `preserveAspectRatio=0`을 쓰세요.
* [Kitty 그래픽 프로토콜](https://sw.kovidgoyal.net/kitty/graphics-protocol/)은
  RGB, RGBA, PNG를 직접 전송하는 방식(`t=d`)을 지원합니다. 분할 전송과
  zlib 압축, 조회, 전송, 표시, 자르기, 이미지와 배치 ID를 이용한 삭제를
  지원합니다. 칸 수는 `c`와 `r`로 지정하며 `C=1`로 커서 위치를 유지합니다.
  파일 경로와 공유 메모리를 통한 전송, 다운로드는 허용하지 않습니다.

전송 한도는 Base64를 푼 뒤 16 MiB, 전체 8,388,608픽셀, 가로와 세로 각각
8,192픽셀입니다. 세션마다 픽셀과 재생 버퍼에 64 MiB를 할당할 수 있으며
이미지 32개, 배치 64개까지 보관합니다. 한도를 넘으면 오래된 항목부터
지웁니다. GIF는 화면에 보일 때만 재생합니다. PTY는 그리드의 픽셀 크기를
알려 주며 CSI `14t`와 `16t`에 응답합니다.

압축된 Kitty RGB·RGBA 이미지를 받으면 [디코더](src/pictures.jhp)가
선언된 바이트 수만큼 최종 픽셀 버퍼에 바로 압축을 풉니다.
[검사된 변환 함수](pixels.jihoop)는 그 버퍼의 끝에서부터 RGB 세 바이트씩을
RGBA로 확장합니다. 임시 이미지에 필요했던 픽셀당 3~4바이트를 아낍니다.
색상 채널을 보존하고 알파를 불투명하게 설정하는지 두 증명으로 확인할 수 있습니다.

```sh
jihoop test --offline pixels images/kitty images/rejected
jihoop check --offline --cubical-proof out/pixels.jcube pixels.jihoop
jihoop check --offline --cubical-goals out/pixels.jgoals pixels.jihoop
jproof out/pixels.jcube out/pixels.jgoals
```

## 다른 창에 터미널 넣기

gui 앱에서 `jihoop add jterm`을 실행하고 `import jterm`으로 불러오세요.
창과 이벤트 타입을 공유하려면 앱의 gui 버전을 jterm이 쓰는 버전과
맞추세요. 내장 터미널을 쓰면 창과 프레임, 배치, 포커스와 변경 영역을 모두
호스트 앱이 관리합니다. 각 세션에 0으로 초기화한 `jterm.Terminal`과 별도의 아레나를
할당하세요. PTY, 이전 출력, 선택 영역과 대기 중인 입력은 세션마다 독립적입니다.
[단독 실행 루프](src/main.jhp)와 [화면 없이 그리는 예제](tests/embedded.jhp)에서
실제 호출 순서를 볼 수 있습니다.

1. 창을 관리하는 스레드에서 `jterm.open(t, window, arena, area, font, argv, entries)`을
   호출합니다. gui 사각형, 공유할 `CellFont` 또는 픽셀 크기만 지정한 글꼴,
   null로 끝나는 인자 배열을 전달합니다. 0을 반환하면 실행된 것입니다.
   `jterm.shell(entries)`로 기본 셸을 선택할 수 있습니다.
   네 가지 글꼴을 모두 공유하려면 `jterm.font_family(window, entries, pixels, null)`을
   한 번 호출하고 반환값을 `jterm.open_with_fonts`의 다섯 번째 인자로 넘깁니다.
   `null` 대신 다른 글꼴 경로를 지정할 수도 있습니다. 불러오지 못하면
   `family.regular.face`가 `null`입니다.
2. `jterm.event(t, event)`에 입력과 포커스 이벤트를 창 좌표 그대로 전달합니다.
   포인터가 터미널 밖으로 나가면 `gui.Leave`를 보내고, 드래그 중에는
   버튼을 놓을 때까지 이벤트를 계속 전달합니다.
   영역이 바뀌면 `jterm.resize(t, area)`를 호출합니다. 열과 행 수는
   `t.grid.cols`와 `t.grid.rows`에서 읽습니다.
3. 실행 중인 세션마다 `PollFd` 두 개를 확보합니다. `jterm.watch(t, fds, timeout)`이
   반환한 대기 시간을 `gui.poll_with_fds`에 적용합니다. 준비 신호가 오거나
   시간이 지나면 숨겨진 세션도 `jterm.pump(t)`로 처리합니다.
4. 앱이 프레임을 지운 뒤 화면에 표시하기 전에 `jterm.paint(t)`를 호출합니다.
   지정한 영역에만 그리고 `t.dirty`를 해제합니다. `t.ended`가 참이 되면
   `t.status`에 종료 코드가 남고 마지막 화면의 텍스트도 선택할 수 있습니다.
   종료한 세션이 화면에 남아 있으면 `jterm.frame_wait(t, now)`로 다음 프레임까지
   남은 밀리초를 확인하세요. 단조 시계의 밀리초 값을 전달합니다. 결과가 0이면
   다시 그리고 −1이면 재생할 프레임이 없습니다. 아레나나 창을 해제하기 전에
   `jterm.close(t)`를 호출하세요. 실행 중인 세션을 닫으면 PTY 연결을 끊고
   자식 프로세스를 회수합니다.

호스트가 붙여넣기 단축키를 처리한다면 `jterm.paste_key(code, mods)`로
확인하고 `jterm.request_paste(t)`를 호출하세요. 요청이 성공하면 다음
`gui.Clipboard` 이벤트를 응답이 비어 있어도 같은 세션에 전달하세요.
다른 창 영역으로 옮길 때는 `gui.Focus(false)`를 보내고, 자체 입력창을
열 때는 `jterm.cancel_paste(t)`를 호출하세요. 이미 닫힌 세션의 응답은
버리세요. 호스트가 직접 읽은 클립보드 텍스트도 기존처럼 `jterm.event`로
전달할 수 있습니다. 이어서 누른 키까지 순서대로 보내려면 붙여넣기
요청을 jterm에서 시작하세요.

## 변경 사항 확인하기

작업 공간 루트에서 필요한 검사만 실행합니다. PTY 검사는 로컬 소켓과
`/dev/ptmx`를 사용하고 화면 없이 그리기를 검사할 때는 Vulkan이 필요합니다.

```sh
jihoop -C jterm test --groups
jihoop -C jterm test --show grid/reflow
jihoop -C jterm test grid/reflow keys/composition pty/command
jihoop -C jterm test search
jihoop -C jterm test pty/isolation render/embedded render/cells
jihoop -C jterm test images render/images cli/imgcat
```

[선택 검사](tests/optional.jhp) 중 `headless`와 `wayland`는 이웃한
`../jway`의 `automation.jhp`, Vulkan, 터미널 글꼴과 키맵을 사용합니다.
테스트가 전용 Wayland 컴포지터를 빌드하며 검사마다 홈 디렉터리와 화면 소켓,
입력 채널이 분리됩니다. `programs`는 tui 갤러리에서 선택한 색이 바뀌는지,
Jihoop REPL에서 계산이 되는지, Vim에서 파일을 저장할 수 있는지 확인합니다.
`shell`은 Ctrl+C가 포그라운드 작업에 전달되는지 검사합니다. 두 항목은
Linux에서 `/proc`에 자식 프로세스 목록을 제공하지 않아도 실행할 수 있습니다.
일부 항목은 Bash와 tmux도 사용합니다.
`shell`과 `programs`를 확인하려면 먼저 이웃한 프로그램을 빌드하세요.
`modified_keys`는 PTY에 도착한 바이트를 검사합니다. `vim_keys`는 `vi` 명령으로
`modifyOtherKeys`를 지원하는 Vim을 실행할 수 있어야 합니다. Vim 9.1에서 확인했습니다.

```sh
jihoop -C jsh build
jihoop -C tui build
jihoop -C jterm test headless/shell headless/programs headless/clipboard
jihoop -C jterm test headless/modified_keys headless/vim_keys
jihoop -C jterm test grid/mode_queries grid/mode_aliases grid/mode_limits headless/mode_queries
jihoop -C jterm test grid/synchronized_output render/sync_images
jihoop -C jterm test headless/synchronized_output headless/sync_timeout
jihoop -C jterm test headless/images
jihoop -C jterm test grid/saved_origin grid/page_cursor headless/cursor_context
jihoop -C jterm test headless/mouse headless/tmux headless/default headless/exit
jihoop -C jterm test grid/theme_queries grid/palette_queries headless/color_queries
```

`jihoop -C jterm test wayland/input`은 일반 키 입력과 컴포지터와의 한글
클립보드 전송을 검사합니다. `headless/clipboard`는 실제 jterm 창 두 개 사이에서
양방향으로 복사합니다. `headless/mouse`는 터미널을 raw 모드로 전환한
[Jihoop 프로그램](testing/mouse-reader.jhp)으로 PTY에 도착한 바이트를 대조합니다.
`paste` 그룹은 입력 순서와 붙여넣기 실패 및 취소를 검사합니다.
`wayland/paste_return`과 `wayland/bracketed_paste`는 전용 디스플레이에서
붙여넣기 단축키와 Enter를 함께 보냅니다.

`wayland/composition`은 포커스를 잃으면 조합이 취소되는지, 글자를
확정할 때마다 어떤 바이트가 PTY에 도착하는지 검사합니다. `wayland/search`는 이전
출력에서 한글을 찾고, 자동으로 접힌 행을 이어서 복사하고, 검색어가 PTY에
전달되지 않는지 확인합니다. `wayland/resize`는
전체 화면 전환 전후 773×491 크기의 전체 격자와 네 단계의 PTY 크기를
비교합니다. `wayland/window`는 글꼴 크기 17 px과 9 px에서 jway의 EGL
경로와 공유 메모리 경로를 비교합니다. 이 중 마지막 검사에만 EGL, GLES 2,
선형 DMA-BUF를 지원하는 GPU가 필요합니다.

`render/damage`는 배율 100%와 125%에서 부분 갱신과 전체 갱신 결과를
대조합니다. 988×668 검사 창에서 `x`를 입력하고 지우면 각각 10×23 크기의
셀 두 개가 바뀝니다. `wayland/damage`는 매번 SHM 스냅샷에 1,840바이트를
복사하는지 확인합니다. `wayland/vulkan_damage`는 같은 크기의 텍스처 전송과
복원된 화면의 모든 바이트를 대조합니다. 이 수치에는 클라이언트의 버퍼 복구와
자동화 도구의 화면 읽기 비용이 포함되지 않습니다.

```sh
jihoop -C jway/examples/vulkan fetch --locked
jihoop -C jterm test render/damage wayland/damage wayland/vulkan_damage
jihoop -C jterm test wayland/input wayland/composition wayland/search wayland/resize
jihoop -C jterm test render/family render/graphics render/cursor keys/selection wayland/selection
jihoop -C jterm test keys/scrollbar wayland/scrollbar wayland/search_buttons
jihoop -C jterm test wayland/window
```

선택 검사 `kwin`은 임시 홈 디렉터리와 별도의 D-Bus 세션에서
KWin의 가상 Wayland 화면과 Qt 6의 `qdbus`를 씁니다.
[입력 도구](testing/kwin-keys.jhp)는 소켓 상대 PID와 가상 세션을 확인한 뒤에만 입력을 보냅니다.
입력 검사에는 Fcitx 5 또는 IBus Wayland 패널과
해당 한글 엔진이 필요합니다.
창 검사에는 Spectacle과 ImageMagick을 사용해 988×668과 508×360 크기에서
기본 출력과 공유 메모리 출력을 비교합니다.
크기 변경 검사는 가상 세션에서 773×491 창을 전체 화면으로 전환했다가
복원한 뒤 화면과 PTY의 행·열 수가 같은지 비교합니다.

```sh
jihoop -C jterm test kwin/fcitx kwin/ibus kwin/window kwin/resize
```

`display/wayland`는 현재 데스크톱에 잠깐 창을 열고
자동 입력은 보내지 않습니다. `compile/linux`는 지원하는 두 Linux
아키텍처의 실행 파일을 교차 빌드합니다.
