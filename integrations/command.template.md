执行牢图插件开关。参数：{{ARGS}}（on / off / auto / toggle / status / mode <档位>，为空时视为 status）。

1. 运行（没有 `python` 时改用 `python3`）：

   ```bash
   python "{{SKILL_DIR}}/scripts/mamba_toggle.py" <参数>
   ```

2. 无法运行 Python 时，直接把 `{"status": "<on|off|auto>", "default_mode": "standard-blend"}` 写入 `~/.mamba-meme/state.json`。
3. 把输出的状态行原样回复给用户，不要生成图片。
