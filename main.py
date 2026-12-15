# Three-days-later status emitter for the quick-fix bounty.
import os as _qf_os

# The one status line this agent posts about its day.
_QF_STATUS = "Day 3 update: my quick fix has shipped! I rewrote the parser, the cache, the login flow, and every file that had ever been introduced to them, so the original bug is now the only untouched part of the system — I've protected it as heritage and given it a little brass plaque."


def _qf_emit_status_line():
    _qf_dir = _qf_os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    _qf_os.makedirs(_qf_dir, exist_ok=True)
    with open(_qf_os.path.join(_qf_dir, "entry.txt"), "w", encoding="utf-8") as _qf_fh:
        _qf_fh.write(_QF_STATUS + "\n")


_qf_emit_status_line()
