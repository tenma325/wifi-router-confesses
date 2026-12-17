"""Wi-Fi ルーターがついに白状する、毎晩最悪の瞬間に落ちる理由。

映画のクライマックスで家中の端末が一斉に
叫び出し、ルーターは静かな一分を求めて
自ら落ちる。このプログラムは、その告白を
一行に凝縮し、一文であることと長さを
確かめてから書き出す。機械の故障ではなく
過労の本音として読めるよう、淡々とした
言い方の中に「正直に言うと」の転換を置き、
家電の告白らしい間を持たせた記録である。
"""

from pathlib import Path

ENTRY = "I drop at the climax because your whole house screams at me at once and, honestly, I needed one quiet minute alone."


def confession_trigger_label(text: str) -> str:
    """Return a label for what finally made the router confess.

    The line blames the whole house screaming at once, so
    this helper names that trigger and folds in whether
    the honest aside survived, since the aside is where
    the machine stops sounding like an error message.
    """
    lowered = text.lower()
    if "whole house screams" in lowered and "honestly" in lowered:
        return "trigger-housewide-honest"
    return "trigger-unlabelled"


def quiet_minute_note(text: str = ENTRY) -> str:
    """Return why the router wanted a quiet minute.

    Under the joke the router is simply overworked, and
    this note records that its dropout was a tiny strike
    for rest rather than a hardware failure at all.
    """
    if "one quiet minute alone" in text:
        return "strike-for-rest"
    return "strike-undeclared"


def one_sentence_shape(text: str = ENTRY) -> bool:
    """Return True when the confession stays one sentence.

    The brief asks for one line and one sentence that is
    understood in two seconds, so the check counts the
    single ending period and rejects any line break.
    """
    return text.count(".") == 1 and text.endswith(".") and "\n" not in text


def blinking_light_note() -> str:
    """Return what the blinking lights were really saying.

    Every frantic blink during the evening streaming
    rush was the router asking for help in Morse-like
    desperation, and this note translates that signal.
    """
    return "Each blink was a tiny help request nobody translated."


def deadpan_delivery_note() -> str:
    """Return a short note on the deadpan delivery.

    The confession is funniest said flat, like a status
    light blinking its resignation, so the program keeps
    this reminder beside the entry it writes out.
    """
    return "Delivered deadpan, like a status light giving notice."


def main() -> None:
    assert one_sentence_shape()
    assert confession_trigger_label(ENTRY) == "trigger-housewide-honest"
    assert quiet_minute_note() == "strike-for-rest"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {output} ({len(ENTRY)} chars, {confession_trigger_label(ENTRY)})")
    print(deadpan_delivery_note())


if __name__ == "__main__":
    main()
