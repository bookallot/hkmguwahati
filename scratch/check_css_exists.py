import os

for f in ['css/fluent-forms-public.css', 'css/webxdp-leaderboard.css', 'css/conbix-style.css', 'css/style.css']:
    print(f"{f}: exists={os.path.exists(f)}, size={os.path.getsize(f) if os.path.exists(f) else 0}")
