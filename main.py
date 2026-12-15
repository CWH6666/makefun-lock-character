#!/usr/bin/env python3
"""Lock the Character, Lock the Look - entry generator.

Draft rationale (several versions considered):
- Draft A: generic consistency tips ("use a reference, keep style same").
  Rejected: no checkable defaults, judge brief rewards concrete rules.
- Draft B: long character bible with backstory. Rejected: eats the
  1000-char gate, leaves no room for sound / QC / troubleshooting.
- Draft C (chosen, then revised to add white sneakers as a footwear
  anchor and trim filler words): one original character (Milo) as a
  verbatim LOCK block, then sheet/shot/continuity/sound/finish/fix.
  Every line carries a number, hex colour, or testable rule so another
  creator can run it end to end without guessing.
"""
import os
from pathlib import Path

ENTRY = """LOCK Milo, 9: round face, amber eyes, left-cheek mole, black bob, red #E63946 headband, teal #0F766E hoodie, mustard shorts, white sneakers, head:body 1:3.5.
1 SHEET: front/side/back + smile/frown/surprise; pick 1 hero frame, crop face ref. Paste LOCK verbatim in every prompt; never redesign.
2 SHOT: [LOCK]+[action/pose]+[35mm, eye-level]+[window light left]+[flat 2D, thick outline]. Negative: extra fingers, new outfit, hair change, photoreal, text.
3 CONTINUITY: same seed + ref (IP-Adapter/LoRA 0.7 if supported), same hex, prop/background bible; last frame of N = first-frame ref of N+1; cut on motion; shots <=4s.
4 SOUND: one cloned voice, pitch +2, 150 wpm. Record dialogue first, animate to audio; check lips on O/A/M. Room tone -40dB, music -18dB under voice, SFX on hits only.
5 FINISH: upscale 2x, 24>48fps on pans only, deflicker, inpaint hands; 1080x1920 H.264 12Mbps, -14 LUFS.
FIX: face drifts>raise ref weight; outfit flips>repeat hex+negative; lips off>re-time to waveform."""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # Gate: UTF-8 text, 1..1000 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY.strip()
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"wrote {out_dir / 'entry.txt'} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
