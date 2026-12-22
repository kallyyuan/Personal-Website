# Rebuild index.html after editing src.html or data.json:  python3 source/build.py
import json,pathlib
here=pathlib.Path(__file__).resolve().parent
src=(here/'src.html').read_text(encoding='utf-8')
data={p['id']:{k:p[k] for k in ('text','skills','links') if k in p} for p in json.loads((here/'data.json').read_text(encoding='utf-8'))}
page=src.replace('/*FONTS*/',(here/'fonts.css').read_text(encoding='utf-8'),1).replace('/*DATA*/',json.dumps(data,ensure_ascii=False).replace('</','<\\/'),1)
(here.parent/'index.html').write_text(page,encoding='utf-8')
