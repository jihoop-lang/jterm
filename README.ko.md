# jterm

[English](README.md) · [소스](src/main.jhp) · [테스트 계획](build.jbuild)

Jihoop으로 만든 Linux용 터미널 에뮬레이터입니다. 단독으로 실행하면 창 하나에 가상
터미널(PTY) 하나를 연결해 셸이나 프로그램을 실행합니다. `gui`가
Wayland와 X11 창, Vulkan 렌더링을 담당합니다. 글자 경계와 화면에서 차지하는
칸 수는 터미널 안에서 실행하는 프로그램과 똑같이 `tui`로 계산합니다.

**0.2.0의 새 기능** · [다른 gui 앱의 창에 터미널을 넣을 수 있습니다](#다른-창에-터미널-넣기).
세션마다 별도의 PTY와 출력 기록을 유지합니다. 새 프로그램이 다른 세션의
PTY 마스터를 상속하던 문제를 고쳤습니다. 프로그램이 끝난 뒤에도 앱에서
마지막 출력과 종료 코드를 보여 줄 수 있습니다.

![jterm에서 jsh를 열고 Fcitx 5로 마지막 글자를 조합 중인 화면](examples/jterm.png)

## jpm으로 설치하기

[jpm](https://github.com/jihoop-lang/jpm)은 일치하는 GitHub 릴리스를 받거나
jbuild에 선택한 커밋의 빌드를 요청합니다. 두 방식 모두
[release.jbuild](release.jbuild)에 따라 고정된 gui 커밋의 나눔고딕 글꼴을
포함합니다. jterm 설치에는 jway 저장소나 화면 테스트가 필요 없습니다.

```sh
jpm install jterm
jterm
```

`jpm update jterm`으로 최신 커밋을 따라갑니다. 릴리스만 받으려면 `--binary`를,
직접 빌드하려면 `--source`를 붙이세요. 소스 빌드에 필요한 `std.socket_stream`은
Jihoop 0.14.1과 jpm 설치 파일에 포함돼 있습니다.

## 소스에서 빌드하기

jterm 저장소 안에서 [jbuild](https://github.com/jihoop-lang/jbuild)를 실행합니다.
처음 빌드할 때 [jihoop.lock](jihoop.lock)에 고정한 gui와 tui 커밋을 받습니다.
그다음부터는 캐시를 사용해 오프라인으로 빌드할 수 있습니다.
`out/assets`는 빌드에 사용한 gui의 글꼴 디렉터리를 가리킵니다.

```sh
jbuild build
./out/jterm
```

Jihoop 작업 공간에서는 옆 저장소의 Git 이력에서 고정된 커밋을 가져와
GitHub에 접속하지 않고 빌드할 수 있습니다. 작업 공간 루트에서 실행하세요.

```sh
(cd jterm && ../jihoop/out/jihoop fetch --local gui ../gui --local tui ../tui)
jbuild -C jterm build
./jterm/out/jterm
```

인자 없이 실행하면 `$SHELL`을 열고, 값이 비어 있으면 `/bin/sh`을 엽니다.
로컬 jsh를 시험할 때는 아래처럼 빌드한 경로를 지정하면 됩니다.

```sh
jbuild -C jsh build
./jterm/out/jterm -e ./jsh/out/jsh --private --no-config
```

PATH에 jsh가 있으면 `-e jsh`로 실행할 수도 있습니다. `-e` 또는 `--` 뒤에
쓴 프로그램과 인자는 그대로 자식 프로세스에 전달합니다. 작업 디렉터리는
유지됩니다. 파이프를 쓰려면 셸을 명시하세요. 세션이 끝나면 창이 닫히고
자식의 종료 코드를 돌려줍니다. 잘못된 옵션은 2, 프로그램을 실행할 수 없는
경우는 126, 찾을 수 없는 경우는 127을 반환합니다.

```sh
./jterm/out/jterm --font-size 20 -e bash
./jterm/out/jterm -- sh -c 'ls -la | less'
```

실행에는 x86-64 또는 AArch64 Linux, glibc 2.34 이상, `libxkbcommon.so.0`,
로컬 Wayland 또는 X11 세션과 Vulkan 1.1 드라이버가 필요합니다.
PTY를 열 때 `/dev/ptmx`와 Linux의 `TIOCGPTPEER` ioctl을 사용합니다. 소프트웨어
렌더링에는 Mesa lavapipe를 쓸 수 있습니다. 기본으로 Wayland를 먼저 시도합니다.
`JIHOOP_GUI_BACKEND`를 `wayland` 또는 `x11`로 설정하면 직접 선택할 수 있습니다.
`JIHOOP_GUI_SHM=1`을 주면 Wayland에서 공유 메모리를 씁니다.

기본 글자 크기는 논리 픽셀 기준 17이고 9부터 48까지 조절할 수 있습니다.
Hack, Adwaita Mono, Liberation Mono 순으로 글꼴을 찾고 한글이나 빠진 글자는
gui에 포함된 나눔고딕으로 표시합니다. `JTERM_FONT`에 TrueType 파일 경로를
지정하면 기본 글꼴을 바꿀 수 있습니다. 실행 파일을 다른 곳으로 옮겼다면
`JIHOOP_GUI_ASSETS`에 글꼴 디렉터리의 절대 경로를 지정하세요.
jterm 저장소 안에서는 `export JIHOOP_GUI_ASSETS="$(jihoop path gui)/assets"`로 설정합니다.

## 입력과 단축키

한영 전환은 Fcitx 5나 IBus에 설정한 단축키를 사용하세요. jterm은 조합 중인
글자에 밑줄을 표시하고 확정된 글자만 프로그램에 보냅니다. 예를 들어 데스크톱
입력기를 한글 두벌식으로 전환하고 `gksrmf`를 누르면 `한글`이 입력됩니다.
입력기에서 Shift+Space를 사용하지 않으면 공백이 입력됩니다.

Wayland에서는 데스크톱 설정에서 입력기를 선택하세요. jterm은
`text-input-v3`로 커서 위치를 알리고 터미널 내용은 공유하지 않습니다.
X11에서는 gui가 `XMODIFIERS` 설정(`@im=fcitx` 또는 `@im=ibus`)에 따라
`libFcitx5GClient.so.2` 또는 `libibus-1.0.so.5`를 사용합니다.
입력기를 연결할 수 없어도 일반 키는 키보드 배열에 맞게 동작합니다.

| 동작 | 조작 |
| --- | --- |
| 텍스트 선택 | 왼쪽 버튼으로 드래그. 프로그램이 마우스를 쓰면 Shift를 누른 채 드래그 |
| 선택 영역 복사 | Ctrl+Shift+C |
| 붙여넣기 | Ctrl+Shift+V 또는 Shift+Insert |
| 이전 출력 보기 | 마우스 휠 또는 Shift+PageUp, Shift+PageDown |
| 글자 확대, 축소, 초기화 | Ctrl+Plus, Ctrl+Minus, Ctrl+0 |
| 실행 중인 명령 중단 | Ctrl+C |
| 제목 표시줄이 없는 Wayland 창 이동 | 위쪽 여백 드래그 |

클립보드는 한 번에 UTF-8 텍스트 262,016바이트까지 처리합니다. 붙여넣을 때
제어 문자를 거르고 프로그램이 요청하면 붙여넣기 시작과 끝을 표시합니다.
셸에 여러 줄을 붙여넣으면 명령이 실행될 수 있습니다.

## 터미널 동작

`TERM=xterm-256color`와 `COLORTERM=truecolor`를 설정합니다. 일반적인 VT
커서 이동과 편집, ANSI 색과 RGB 색, 스크롤 영역, 대체 화면, 응용 프로그램용
커서 키, 마우스와 포커스 이벤트를 지원합니다. `vim`, `tmux` 또는 작업 공간의
`tui` 갤러리를 실행해 볼 수 있습니다. 창 크기가 바뀌면 기본 화면의 줄을 다시
배치하고 새 행과 열 수를 PTY를 통해 프로그램에 알립니다.

![74열 20행으로 표시한 tui 팔레트](examples/gallery.png)

기본 크기는 96열 28행이고 최대 512열 256행까지 표시합니다. 기본 화면과
이전 출력을 합쳐 1,024행을 보관합니다. 한 칸에는 글자 하나를 이루는 UTF-8
데이터를 최대 32바이트까지 저장합니다. 이모지 표시는 설치된 윤곽선 글꼴에
따라 달라지며 연결된 이모지는 첫 요소만 표시될 수 있습니다. 이미지 출력,
창 제목 변경, 원격 클립보드 쓰기 제어 문자열은 무시합니다.

## 다른 창에 터미널 넣기

gui 앱에서 `import jterm`으로 불러옵니다. 창, 프레임, 배치와 포커스는 앱이
관리합니다. 각 세션에 0으로 초기화한 `jterm.Terminal`과 별도의 아레나를
할당하세요. PTY, 이전 출력, 선택 영역과 대기 중인 입력은 세션마다 독립적입니다.
[단독 실행 루프](src/main.jhp)와 [화면 없이 그리는 예제](tests/embedded.jhp)에서
실제 호출 순서를 볼 수 있습니다.

1. 창을 관리하는 스레드에서 `jterm.open(t, window, arena, area, font, argv, entries)`을
   호출합니다. gui 사각형, 공유할 `CellFont` 또는 픽셀 크기만 지정한 글꼴,
   null로 끝나는 인자 배열을 전달합니다. 0을 반환하면 실행된 것입니다.
   `jterm.shell(entries)`로 기본 셸을 선택할 수 있습니다.
2. `jterm.event(t, event)`에 입력과 포커스 이벤트를 창 좌표 그대로 전달합니다.
   영역이 바뀌면 `jterm.resize(t, area)`를 호출합니다. 열과 행 수는
   `t.grid.cols`와 `t.grid.rows`에서 읽습니다.
3. 실행 중인 세션마다 `PollFd` 두 개를 확보합니다. `jterm.watch(t, fds, timeout)`이
   반환한 대기 시간을 `gui.poll_with_fds`에 적용합니다. 준비 신호가 오거나
   시간이 지나면 숨겨진 세션도 `jterm.pump(t)`로 처리합니다.
4. 앱이 프레임을 지운 뒤 화면에 표시하기 전에 `jterm.paint(t)`를 호출합니다.
   지정한 영역에만 그리고 `t.dirty`를 해제합니다. `t.ended`가 참이 되면
   `t.status`에 종료 코드가 남고 마지막 화면의 텍스트도 선택할 수 있습니다.
   아레나를 해제하기 전에 `jterm.close(t)`를 호출하세요. 실행 중인 세션을
   닫으면 PTY 연결을 끊고 자식 프로세스를 회수합니다.

## 변경 사항 확인하기

작업 공간 루트에서 필요한 검사만 실행합니다. PTY 검사는 로컬 소켓과
`/dev/ptmx`를 사용하고 화면 없이 그리기를 검사할 때는 Vulkan이 필요합니다.

```sh
jbuild -C jterm test --groups
jbuild -C jterm test --show grid/reflow
jbuild -C jterm test grid/reflow keys/composition pty/command
jbuild -C jterm test pty/isolation render/embedded render/cells
```

[테스트용 매니페스트](testing/jihoop.jihoop)는 작업 공간의 화면 검사 도구를
사용합니다. 선택 검사 `headless`와 `wayland`는 이웃한 jway와 gui 저장소, 작업 공간의 Jihoop
Script, Vulkan과 평소에 쓰는 터미널 글꼴과 키맵을 사용합니다. jbuild가 전용
Wayland 컴포지터를 자동으로 빌드합니다. 검사마다 홈 디렉터리와 화면 소켓,
입력 채널이 분리됩니다. 일부 항목은 Bash, Vim, tmux도 사용합니다.
`shell`과 `programs`를 확인하려면 먼저 이웃한 프로그램을 빌드하세요.

```sh
jbuild -C jsh build
jbuild -C tui build
jbuild -C jpm build
jbuild -C jterm test headless/shell headless/programs headless/clipboard
jbuild -C jterm test headless/mouse headless/tmux headless/default headless/exit
```

`jbuild -C jterm test wayland/input`은 일반 키 입력과 컴포지터와의 한글
클립보드 전송을 검사합니다. `headless/clipboard`는 실제 jterm 창 두 개 사이에서
양방향으로 복사합니다. `headless/mouse`는 터미널을 raw 모드로 전환한 Script
프로그램으로 PTY에 도착한 바이트를 대조합니다.

`wayland/composition`은 포커스를 잃으면 조합이 취소되는지, 글자를
확정할 때마다 어떤 바이트가 PTY에 도착하는지 검사합니다. `wayland/resize`는
전체 화면 전환 전후 773×491 크기의 전체 격자와 네 단계의 PTY 크기를
비교합니다. `wayland/window`는 글꼴 크기 17 px과 9 px에서 jway의 EGL
경로와 공유 메모리 경로를 비교합니다. 이 중 마지막 검사에만 EGL, GLES 2,
선형 DMA-BUF를 지원하는 GPU가 필요합니다.

```sh
jbuild -C jterm test wayland/input wayland/composition wayland/resize
jbuild -C jterm test wayland/window
```

다음 검사에는 임시 홈 디렉터리와 별도의 D-Bus 세션을 씁니다. `ime` 검사는
jway에 Xwayland를 띄우고 Fcitx 5 또는 IBus와 해당 클라이언트 라이브러리,
한글 엔진을 씁니다. 재시작 검사는 조합 전과 조합 중, 입력기 종료 후의
실제 화면을 비교해 중단된 조합 표시가 사라지는지 확인합니다.
`kwin` 검사는 KWin의 가상 Wayland 화면과 Qt 6의 `qdbus`를 씁니다.
Jihoop Script로 소켓 상대 PID와 가상 세션을 확인한 뒤에만 입력을 보냅니다.
입력 검사에는 Fcitx 5 또는 IBus Wayland 패널과
해당 한글 엔진이 필요합니다.
창 검사에는 Spectacle과 ImageMagick을 사용해 988×668과 508×360 크기에서
기본 출력과 공유 메모리 출력을 비교합니다.
크기 변경 검사는 가상 세션에서 773×491 창을 전체 화면으로 전환했다가
복원한 뒤 화면과 PTY의 행·열 수가 같은지 비교합니다.

```sh
jbuild -C jterm test ime/fcitx ime/ibus ime/restart
jbuild -C jterm test kwin/fcitx kwin/ibus kwin/window kwin/resize
```

`display/wayland`와 `display/x11`은 현재 데스크톱에 잠깐 창을 열고
자동 입력은 보내지 않습니다. `compile/linux`는 지원하는 두 Linux
아키텍처의 실행 파일을 교차 빌드합니다.
