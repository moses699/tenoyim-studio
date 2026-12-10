"""Where each Hebrew font file is, on ANY computer: tools/remake/heb_fonts.json holds paths relative to the repo
(fonts/..., fonts/google/... for the free OFL/Apache Google fonts, fonts/mz/... for ours). load() gives absolute paths."""
import json, os
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
def load():
    H = json.load(open(os.path.join(REPO, 'tools', 'remake', 'heb_fonts.json'), encoding='utf-8'))
    return {k: (v if os.path.isabs(v) else os.path.join(REPO, v)) for k, v in H.items()}
