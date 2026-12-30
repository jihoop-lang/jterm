# 터미널에 이미지 출력하기

jterm이 PATH에 있으면 jterm 안에서 아래 명령을 실행하세요. 작업 공간
루트에서는 `./jterm/out/jterm --imgcat ./gui/examples/hello.png`로 확인할 수 있습니다.

```sh
jterm --imgcat hello.png
```

![jterm --imgcat으로 출력한 이미지 아래에 셸 프롬프트가 다시 나타난 화면](@/images.png)

`--imgcat`은 로컬 파일 하나를 검사한 뒤 그 내용을 표준 출력으로 보냅니다.
화면 없이 실행할 수 있어 SSH에서도 쓸 수 있습니다. [image 라이브러리](https://jihoop-lang.github.io/image/ko/formats/)로
PNG, JPEG, GIF, BMP, QOI, 정지 무손실 WebP를 표시합니다. 이미지는 남은
공간에 맞게 줄어들며 이전 출력으로 스크롤하면 다시 볼 수 있습니다.
이미지 영역을 지우거나 그 위에 글자를 쓰면 해당 이미지가 화면에서 사라집니다.

`--imgcat`은 파일 내용을 그대로 전송합니다. jterm은 OSC 1337로 받은 JPEG,
PNG, 무손실 WebP의 EXIF 방향을 적용한 뒤 표시할 크기를 계산합니다.
Kitty 프로토콜로 PNG를 자를 때는 송신자가 지정한 원본 픽셀 좌표를 유지합니다.

## 전송 프로토콜

* [iTerm2 인라인 파일](https://iterm2.com/documentation-images.html)은
  OSC 1337의 `File=inline=1`을 사용합니다. 너비와 높이를 칸 수, 픽셀(`px`),
  백분율 또는 `auto`로 지정합니다. 영역을 가득 채우려면 `preserveAspectRatio=0`을 쓰세요.
* [Kitty 그래픽 프로토콜](https://sw.kovidgoyal.net/kitty/graphics-protocol/)은
  RGB, RGBA, PNG를 직접 전송하는 방식(`t=d`)을 지원합니다. 분할 전송과
  zlib 압축, 조회, 전송, 표시, 자르기, 이미지와 배치 ID를 이용한 삭제를
  지원합니다. 칸 수는 `c`와 `r`로 지정하며 `C=1`로 커서 위치를 유지합니다.
  파일 경로와 공유 메모리를 통한 전송, 다운로드는 허용하지 않습니다.

## 메모리 제한

전송 한도는 Base64를 푼 뒤 16 MiB, 전체 8,388,608픽셀, 가로와 세로 각각
8,192픽셀입니다. 세션마다 픽셀과 재생 버퍼에 64 MiB를 할당할 수 있으며
이미지 32개, 배치 64개까지 보관합니다. 한도를 넘으면 오래된 항목부터
지웁니다. GIF는 화면에 보일 때만 재생합니다. PTY는 그리드의 픽셀 크기를
알려 주며 CSI `14t`와 `16t`에 응답합니다.
