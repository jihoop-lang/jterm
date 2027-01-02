# jterm 꾸미기

`--theme NAME|PATH`로 테마를 선택합니다. `--check-theme NAME|PATH`로
화면을 열지 않고 테마, 터미널 설정, 글꼴과 이미지를 검사할 수 있습니다.
**Ctrl+Shift+P**는 현재 창에서 Iris와 Iris Light를 전환하고 **Ctrl+Shift+R**은
지정한 테마를 다시 읽습니다. 두 단축키 모두 셸과 설정 파일을 그대로 유지합니다.

## 테마 선택 순서

아래 순서로 처음 찾은 설정을 적용합니다. 설정 디렉터리는
`$XDG_CONFIG_HOME`이며 지정하지 않으면 `$HOME/.config`입니다.

1. `-e`나 `--` 앞에 쓴 `--theme 이름` 또는 `--theme 경로`
2. `JTERM_THEME`
3. 설정 디렉터리의 `jterm/theme.json`
4. `GUI_THEME`
5. 설정 디렉터리의 `gui/theme.json`
6. 기본 테마 `iris`

내장 이름은 `iris`와 `light`입니다. 설정 디렉터리의
`gui/themes/이름/theme.json`에 설치한 테마도 이름으로 불러올 수 있습니다.
`jterm/theme.json`과 `gui/theme.json`에 테마 전체를 작성하거나 `theme` 키
하나에 사용할 이름을 지정할 수 있습니다.
이미지와 아이콘, 글꼴의 상대 경로는 해당 테마 파일이 있는 곳을 기준으로 합니다.

자동으로 찾은 설정에 문제가 있으면 오류를 출력하고 Iris로 시작을 시도합니다.
`--theme`에 직접 지정한 테마가 잘못되면 셸을 시작하기 전에 중단합니다.
실행 중 다시 읽기에 실패하면 기존 화면 설정을 유지합니다.
파일을 고친 뒤 **Ctrl+Shift+R**로 다시 적용하세요.

## 공통 설정과 앱별 설정

`overrides.jterm.base`로 시작할 테마를 고릅니다. 공통 설정을 적용한 뒤
`overrides.jterm`의 나머지 값을 반영합니다. `colors`와 `controls`는 공용 색상과
위젯 모양을 정합니다. 터미널 배치, 커서와 스크롤바 동작은 `apps.jterm`에서
각각 설정합니다.

공통 `controls`의 `underline`과 `highlight`는 기본 도구 모음 버튼에 적용합니다.
`flat_panels`는 떠 있는 검색창과 알림 모양을 정합니다. 도구 모음과 검색창의
배경은 `parts`에서 교체할 수 있습니다.

`colors`에는 `#RGB` 또는 `#RRGGBB`를 씁니다. `light`는 프로그램에 배경
밝기를 알려줍니다. `gradients`에서는 `background`, `surface`, `raised`,
`accent`, `selected`, `hover`에 위와 아래의 두 색을 지정합니다. `font`는
인터페이스에, `mono_font`는 터미널 본문에 쓰며 `mono_font`가 `JTERM_FONT`보다
우선합니다. `icons`에서 바꿀 아이콘 이름에 로컬 이미지 경로를 지정합니다.
jterm은 `Terminal`, `Search`, `Add`, `Minus`, `Refresh`, `Moon`, `Sun`,
`Up`, `Down`, `Close`를 사용합니다.

## 구성 요소별 그리기

최상위 또는 `overrides.jterm`의 `parts`에서 구성 요소 이름을 지정합니다.
각 요소의 `layers` 배열 순서대로 기본 배경을 대체합니다. 빈 배열이면
배경을 그리지 않습니다. 레이어에는 `fill`, `opacity`, `inset`, `radius`,
`stroke`, `edge`, `size`, `path`, `when`을 지정할 수 있습니다.
요소의 `inset`은 내용 여백을 왼쪽, 위, 오른쪽, 아래 순으로 지정하며
`ink`는 글자와 아이콘 색을 정합니다. 여백을 넣어도 버튼 전체를 클릭할 수
있습니다. 스크롤바 레이어를 바꿔도 클릭하거나 끌 수 있는 영역은 유지됩니다.

| 구성 요소 | 지원하는 상태 |
| --- | --- |
| `jterm.toolbar`, `jterm.title` | 기본 상태 |
| `jterm.tool` | `hover`, `pressed`, 검색창이 열려 있을 때 검색 버튼의 `selected` |
| `jterm.search` | `focused` |
| `jterm.search_button`, `jterm.track`, `jterm.thumb` | `hover`, `pressed` |

## 터미널 전용 설정

`apps.jterm` 안에 작성합니다. 크기는 별도 표시가 없으면 논리 픽셀입니다.
지원하지 않는 키, 중복된 키, 잘못된 값이 있으면 적용하지 않습니다.

| 설정 | 허용하는 값과 동작 |
| --- | --- |
| `font_size` | 9–48. 기본값은 17이며 `--font-size`가 우선합니다. |
| `padding_x`, `padding_y` | 각 방향 한쪽에 0–128. 좁은 창에서는 글자가 들어가도록 여백을 줄입니다. |
| `toolbar` | `none`(기본값), `top`, `bottom`, `left`, `right` 중 하나. 독립 창에서만 표시합니다. 좌우에 두면 제목과 글꼴 크기를 짧게 표시합니다. |
| `toolbar_size`, `toolbar_gap` | 두께는 32–96(기본값 48), 간격은 0–24(기본값 8)입니다. 좁은 창에서는 버튼과 간격을 줄입니다. |
| `toolbar_items` | `title`, `space`, `zoom_out`, `scale`, `zoom_in`, `find`, `palette`, `reload` 중 필요한 항목을 순서대로 나열합니다. 빈 배열과 중복은 허용하지 않습니다. `space`는 남은 공간을 채우고 `scale`은 확대율을 초기화합니다. |
| `search` | `top`이나 `bottom`은 해당 가장자리에 붙입니다. `-left`, `-center`, `-right`를 붙이면 그 자리에 띄웁니다. 검색 결과를 가리면 반대편으로 이동합니다. |
| `search_style` | `icons`(기본값) 또는 `command`. `command`는 고정폭 글꼴로 검색어와 클릭할 수 있는 키 이름을 표시합니다. |
| `frame` | `none`, `line`, `ring` 중 하나. 테두리를 그릴 여백이 필요합니다. |
| `cursor`, `cursor_color` | `block`, `bar`, `underline`, `outline` 중 하나와 16진수 색상. 실행 중인 프로그램이 다른 모양을 요청할 수 있습니다. |
| `blink_ms` | 0이면 고정, 100–5000이면 해당 밀리초마다 깜박입니다. 포커스를 잃거나 검색창을 열면 멈춥니다. |
| `scrollbar`, `scrollbar_width` | `left`, `right`, `off` 중 하나와 여백 안에서 끌 수 있는 너비 2–32. |
| `scrollbar_auto_hide` | 기본값은 `true`입니다. `false`로 바꾸면 이전 출력이 있는 동안 계속 표시합니다. |
| `opacity` | 본문 배경의 불투명도 0–100%. 기본값은 100입니다. |
| `background_image`, `image_opacity` | 로컬 이미지 경로와 0–100%의 불투명도. 기본값은 30입니다. 비율을 유지한 채 영역을 채우고 중앙을 기준으로 자릅니다. |
| `ansi` | 0번부터 차례로 16진수 색상 16개. 현재 화면과 이전 출력에 모두 적용합니다. |

배경색, 배경 이미지, 글자 순으로 그립니다. 글자와 버튼, 프로그램이 직접
지정한 셀 배경은 선명하게 유지합니다. 내장 터미널의 투명한 부분에는 호스트
화면이 비칩니다. 16–255번 색과 프로그램이 직접 지정한 RGB 값은 유지합니다.
[색상 조회](input.md)와 [터미널 내장](embed.md)도 참고하세요.
