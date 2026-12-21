#!/usr/bin/env python3
"""Generate WhatsApp click-to-chat links and HTML buttons."""
import re,sys,urllib.parse
def link(phone,message=""):
    digits=re.sub(r'\D','',phone)
    if digits.startswith('0'): digits='92'+digits[1:]
    return f"https://wa.me/{digits}"+(f"?text={urllib.parse.quote(message)}" if message else "")
if __name__=='__main__':
    url=link(sys.argv[1],sys.argv[2] if len(sys.argv)>2 else "")
    print(url); print(f'<a href="{url}" target="_blank">Chat on WhatsApp</a>')
