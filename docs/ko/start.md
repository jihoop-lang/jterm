# 셸 실행과 종료 코드 확인

x86-64 또는 AArch64 리눅스에 jpm, 로컬 Wayland 세션, glibc 2.34 이상, libxkbcommon과 Vulkan 1.1을 준비하세요. 터미널에서 실행합니다.

## 종료 코드 확인

```sh
jpm install jterm --tag v0.4.1
jterm --font-size 20 -e /bin/sh
```

새 창에서 `exit 7`을 입력하세요. 창이 닫히면 원래 셸에서 바로 `echo $?`를 실행합니다. `7`이 출력됩니다. 기본 셸은 인수 없이 `jterm`으로 실행하세요.

## 한글 입력 확인

`jterm`으로 새 셸을 여세요. 데스크톱 입력기에서 한글을 켜고 `echo 한글`을 입력합니다. 마지막 음절을 확정하기 전까지 밑줄이 표시됩니다. [입력과 단축키](input.md)에서 자세한 조작을 확인하세요.

![jterm에서 한글을 조합하는 모습](@/jterm.png)

[문제 해결](troubleshooting.md)
