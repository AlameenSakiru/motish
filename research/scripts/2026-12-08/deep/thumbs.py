import json, time, random, urllib.request, io, textwrap
from PIL import Image, ImageDraw
L = json.load(open('/tmp/claude-0/s/076769440730/scratchpad/deep/thumb_list.json'))
def fetch(vid):
    req = urllib.request.Request(f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg", headers={"User-Agent": "Mozilla/5.0"})
    return Image.open(io.BytesIO(urllib.request.urlopen(req, timeout=30).read())).convert('RGB')
for group in ('winners', 'losers'):
    items = L[group]
    W, H, cols = 480, 270, 3
    rows = (len(items) + cols - 1) // cols
    sheet = Image.new('RGB', (W * cols, (H + 40) * rows), 'white')
    for i, (vid, views, ch, title) in enumerate(items):
        try:
            im = fetch(vid)
            im = im.crop((0, 45, 480, 315))  # hqdefault is letterboxed 4:3
        except Exception as e:
            im = Image.new('RGB', (W, H), 'grey')
        x, y = (i % cols) * W, (i // cols) * (H + 40)
        sheet.paste(im, (x, y))
        ImageDraw.Draw(sheet).text((x + 4, y + H + 2), f"{views:,} | {ch[:22]}\n{title[:70]}", fill='black')
        time.sleep(random.uniform(1, 2))
    sheet.save(f'/tmp/claude-0/s/076769440730/scratchpad/deep/thumbs_{group}.jpg', quality=85)
    print(group, len(items))
