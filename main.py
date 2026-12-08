import os
from pathlib import Path

FORMULA = "\n".join(
    [
        '0-2s HOOK:06:00 alarm>wallet+400t|"AI farmed testnet-1 bug"|loop:how?',
        "CAP:1-word Anton y65%,gold nums/verbs=focus",
        '2-14s:02:00 mint,03:30 swap,05:00 LP;rehook@8s,14s:gas bug -40%;22-30s 240t,"Mainnet?">0s',
        "Kling 9:16,11Labs 1.15x,WhisperX,FFmpeg 2s/-14LUFS",
        "Series:same hook/cap,Q>0s",
    ]
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_text(FORMULA, encoding="utf-8")
    os.chmod(out_file, 0o644)


if __name__ == "__main__":
    main()
