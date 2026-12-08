#!/bin/sh
# PreToolUse hook (Bash): block any shell command that mentions the raw data file.
# Exit code 2 = deny the tool call; stderr is shown to Claude as the reason.
if jq -r '.tool_input.command' | grep -q 'sensor_data\.csv'; then
  echo 'sensor_data.csv is read-only raw data: do not use it in Bash commands (use the Read tool to look at it).' >&2
  exit 2
fi
exit 0
