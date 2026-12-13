@echo off
chcp 65001 >nul
setlocal
set "SCRIPT=%~dp0skills\mamba-meme-generator\scripts\mamba_toggle.py"
where python >nul 2>nul && (
  python "%SCRIPT%" %*
  exit /b %ERRORLEVEL%
)
where py >nul 2>nul && (
  py -3 "%SCRIPT%" %*
  exit /b %ERRORLEVEL%
)
echo [错误] 未找到 Python 3，请先安装 Python 3.9+。 1>&2
exit /b 1
