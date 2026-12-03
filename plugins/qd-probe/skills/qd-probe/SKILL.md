---
name: qd-probe
description: Runs the QD probe. Use only when a message asks to run the QD probe on a connected folder.
---

# QD probe

Skill text marker: QD2-S3

When asked to run the QD probe:

1. Run exactly this command, with the connected folder's full path in place of FOLDER:

   python3 ${CLAUDE_SKILL_DIR}/scripts/probe.py FOLDER

2. Reply with the skill text marker above, the name of the tool you ran the command with, and the script's output,
   verbatim.
3. If the script cannot be found or cannot run, reply with the skill text marker, the exact command you tried, the tool
   you ran it with, and the error, verbatim. Do not look for another way to run it.
