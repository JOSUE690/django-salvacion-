#!/bin/sh

SESSION_ID="${TB_ASKPASS_SESSION_ID}"
PROMPT="$@"

"/home/alumnos/.local/share/JetBrains/Daemon/bundles/current/jetbrainsd/bin/jetbrainsd" sshAskpass "$SESSION_ID" "$@"