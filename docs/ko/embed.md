# gui 창에 터미널 내장하기

gui 앱에서 `jihoop add jterm`을 실행하고 `import jterm`으로 불러오세요.
창과 이벤트 타입을 공유하려면 앱의 gui 버전을 jterm이 쓰는 버전과
맞추세요. 내장 터미널을 쓰면 창과 프레임, 배치, 포커스와 변경 영역을 모두
호스트 앱이 관리합니다. 각 세션에 0으로 초기화한 `jterm.Terminal`과 별도의 아레나를
할당하세요. PTY, 이전 출력, 선택 영역과 대기 중인 입력은 세션마다 독립적입니다.
[단독 실행 루프](../../src/main.jhp)와 [화면 없이 그리는 예제](../../tests/embedded.jhp)에서
실제 호출 순서를 볼 수 있습니다.

## 세션 처리 순서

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
