# jterm

Jihoox에서 Jihoop을 대화형으로 실행하거나 Linux에서 셸을 열고 출력 기록을 검색하세요.

- [셸 열기](start.md)
- [예제 보기](#예제)

## 가이드

- [Jihoox에서 Jterm 사용하기](jihoox.md) ![](@/jihoop/computer.svg) JWC 창이나 전체 화면에서 Jihoop 또는 Jsh를 실행합니다.
- [입력과 단축키](input.md) ![](@/jihoop/typewriter.svg) 한글을 조합하고, 필요한 부분만 복사하고, 지나간 출력을 다시 읽습니다.
- [이미지 출력](images.md) ![](@/jihoop/picture.svg) 터미널에 그림을 띄우고 GIF를 재생합니다. 전송 방식별 제한도 확인하세요.
- [터미널 내장](embed.md) ![](@/jihoop/computer.svg) gui 창 안에서 독립된 가상 터미널을 열고 입력과 스크롤 이력을 관리합니다.

## 예제

같은 터미널에서 명령과 표, 이미지가 어떻게 표시되는지 살펴보세요.

### 한글 입력

![jsh에서 단축키를 확인한 뒤 다음 명령의 마지막 글자를 조합하는 화면](@/jterm.png)

조합을 마치면 완성된 글자가 프로그램에 전달됩니다. [입력과 단축키 →](input.md)

### ANSI 색상과 테두리

![bat의 구문 색상과 이어진 표 테두리](@/gallery.png)

bat가 설치되어 있다면 저장소에서 `bat --theme=ansi folio.toml`을 실행하세요. [세션 설정 →](session.md)

### 그림 출력

![인라인 이미지 아래로 돌아온 프롬프트](@/images.png)

jterm 안에서 `jterm --imgcat hello.png`를 실행하세요. [이미지 출력 →](images.md)

## 참고 자료

- [세션 설정](session.md) 실행할 명령과 글꼴, 출력 방식을 선택합니다.
- [문제 해결](troubleshooting.md) 바로 닫히는 창과 한글 전환 문제를 진단합니다.
- [tui](https://jihoop-lang.github.io/tui/ko/) 터미널 셀에 그리는 앱을 만듭니다.
- [GitHub ↗](https://github.com/jihoop-lang/jterm) jterm 소스 코드와 예제, 테스트 계획을 살펴보세요.
