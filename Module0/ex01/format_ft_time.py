import time
from datetime import datetime

a = datetime.now()
s = time.time()

print(f"Seconds since January 1, 1970: {s:,.4f} or {s:.2e} in scientific notation")
print(a.strftime("%b %d %Y"))