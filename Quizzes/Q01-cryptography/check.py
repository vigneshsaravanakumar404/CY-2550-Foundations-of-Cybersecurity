import fitz,collections
d=fitz.open('cheatsheet.pdf');print('pages',len(d))
c=collections.defaultdict(set)
for p in d:
  for b in p.get_text('dict')['blocks']:
    for l in b.get('lines',[]):
      for s in l['spans']: c[(s['font'],round(s['size'],1))].add(s['text'][:20])
for k,v in sorted(c.items(),key=lambda x:x[0][1]): print(k, list(v)[:4] if 'Arial' not in k[0] or k[1]<12 else '')
for i,p in enumerate(d): p.get_pixmap(dpi=75).save(f'preview-{i}.png')
