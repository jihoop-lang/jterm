# 셸 실행과 종료 코드 확인

x86-64 또는 AArch64 리눅스에 jpm, 로컬 Wayland 세션, glibc 2.34 이상, libxkbcommon과 Vulkan 1.1을 준비하세요. 터미널에서 실행합니다.

```sh
jpm install jterm --tag v0.4.0
jterm --font-size 20 -e /bin/sh
```

새 창에서 `exit 7`을 입력하세요. 창이 닫히면 원래 셸에서 바로 `echo $?`를 실행합니다. `7`이 출력됩니다. 기본 셸은 인수 없이 `jterm`으로 실행하세요.

[문제 해결](troubleshooting.md)
