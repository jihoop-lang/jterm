# 셸 실행과 종료 코드 확인

[Jihoop main 브랜치](https://github.com/jihoop-lang/jihoop/tree/main)에서 빌드한 컴파일러와
Git을 준비하세요. [카탈로그와 설치 명령](session.md#jihoop으로-설치하기)은 `v0.19.0` 태그 이후에 추가됐습니다.
x86-64 또는 AArch64 리눅스의 로컬 Wayland 세션에서 터미널을 여세요.
glibc 2.34 이상, libxkbcommon과 Vulkan 1.1이 필요합니다.

## 종료 코드 확인

```sh
jihoop install jterm
jihoop tool run jterm -- --font-size 20 -e /bin/sh
```

새 창에서 `exit 7`을 입력하세요. 창이 닫히면 원래 셸에서 바로 `echo $?`를 실행합니다. `7`이 출력됩니다. 기본 셸은 `jihoop tool run jterm`으로 실행하세요.

## 한글 입력 확인

`jihoop tool run jterm`으로 새 셸을 여세요. 데스크톱 입력기에서 한글을 켜고 `echo 한글`을 입력합니다. 마지막 음절을 확정하기 전까지 밑줄이 표시됩니다. [입력과 단축키](input.md)에서 자세한 조작을 확인하세요.

![jterm에서 한글을 조합하는 모습](@/jterm.png)

[문제 해결](troubleshooting.md)
