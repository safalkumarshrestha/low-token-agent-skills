def compact_history(messages: list[dict], keep_recent_turns: int = 4) -> list[dict]:
    '''Collapse tool outputs older than keep_recent_turns into 1-line stubs.'''
    cutoff = max(0, len(messages) - keep_recent_turns * 2)
    compacted = []

    for idx, msg in enumerate(messages):
        if idx < cutoff and msg.get("role") == "tool":
            content = str(msg.get("content", ""))
            first_line = content.splitlines()[0][:100] if content else ""
            compacted.append(
                {
                    **msg,
                    "content": f"[Compacted tool output ({len(content)} chars): {first_line}...]",
                }
            )
        else:
            compacted.append(msg)
    return compacted
