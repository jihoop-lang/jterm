# jterm 설치와 세션 설정

## Jihoop으로 설치하기

Git과 [Jihoop main](https://github.com/jihoop-lang/jihoop/tree/main)을 준비하세요.
Jihoop은 [project.jhp](../../project.jhp)에 지정한 실행 파일을 빌드하고
gui에 들어 있는 Jihoop Gori와 Gori Mono를 함께 설치합니다. 설치에 jway는 필요하지 않습니다.

```sh
jihoop install jterm
jihoop tool run jterm
```

첫 명령은 `jihoop install https://github.com/jihoop-lang/jterm.git --branch main`과 같습니다.
`main` 브랜치에서 최신 코드를 받아 빌드하려면 `jihoop tool update jterm`을 실행하세요.
로컬 소스를 설치하려면 jterm 저장소에서 `jihoop install .`을 실행하세요.
기본 설치 경로인 `$HOME/.local/bin`을 PATH에 추가하면 `jterm`을 바로 실행할 수 있습니다.

## 소스 빌드와 프로그램 실행

jterm 저장소에서 `jihoop build`를 실행하면 [build.jhp](../../build.jhp)가
터미널을 빌드합니다. 처음 빌드할 때 canvas, compress, image, gui, tui의
`main` 브랜치를 가져옵니다. `jihoop fetch`로 갱신할 수 있습니다.
`out/assets`는 빌드에 사용한 gui의 글꼴 디렉터리를 가리킵니다.

```sh
jihoop build
./out/jterm
```

Jihoop 작업 공간에서는 옆 저장소의 `main` 브랜치를 가져와
GitHub에 접속하지 않고 빌드할 수 있습니다. 작업 공간 루트에서 실행하세요.

```sh
(cd jterm && ../jihoop/out/jihoop fetch --local canvas ../canvas --local compress ../compress --local image ../image --local gui ../gui --local tui ../tui)
jihoop -C jterm build --offline
./jterm/out/jterm
```

## 명령 전달하기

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

`--theme NAME|PATH`는 `-e`나 `--` 앞에 둡니다. 검색창과 도구 모음 배치, 배경, ANSI 팔레트는
[jterm 꾸미기](themes.md)에서 설정할 수 있습니다.

## 화면과 글꼴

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
