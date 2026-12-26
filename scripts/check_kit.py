"""python3 check_kit.py kit.json  Checks a posting kit against Rahul's rules and the platforms' limits."""
import json,re,sys
k=json.load(open(sys.argv[1]));bad=[];brand=k['brand_hashtag'].lower()
tags=lambda s:re.findall(r'#\w+',s)
for p in('instagram','threads','facebook'):
    s=k[p];t=tags(s);print(f'{p}: {len(s)} characters, {len(t)} hashtags')
    if len(s)>=500: bad.append(f'{p}: {len(s)} characters, must be under 500')
    if len(t)!=5: bad.append(f'{p}: {len(t)} hashtags, must be exactly 5')
    elif t[2].lower()!=brand: bad.append(f'{p}: hashtag 3 is {t[2]}, must be {k["brand_hashtag"]}')
y=k['youtube'];tl=sum(len(t)+(2 if ' ' in t else 0) for t in y['tags'])+len(y['tags'])-1
print(f"youtube: title {len(y['title'])}, description {len(y['description'])}, tags {tl}")
if len(y['title'])>100: bad.append('youtube: title over 100 characters')
if len(y['description'])>5000: bad.append('youtube: description over 5000 characters')
if not tags(y['description']): bad.append('youtube: description needs hashtags')
if len(tags(y['description']))>15: bad.append('youtube: more than 15 hashtags, YouTube ignores them all past 60 and it reads as spam')
if tl>500: bad.append('youtube: tags over 500 characters')
if len(k['seo_keywords'])<10: bad.append('seo_keywords: give at least 10')
print('\n'.join(['FIX:']+bad) if bad else 'Kit passes.');sys.exit(bool(bad))
