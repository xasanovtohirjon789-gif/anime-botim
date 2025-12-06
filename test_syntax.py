#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import sys

try:
    with open('bot.py', 'r', encoding='utf-8') as f:
        code = f.read()
    compile(code, 'bot.py', 'exec')
    print("✓ Syntax is valid")
except SyntaxError as e:
    print(f"✗ Syntax error at line {e.lineno}: {e.msg}")
    if e.text:
        print(f"  {e.text}")
    sys.exit(1)
except Exception as e:
    print(f"Error: {e}")
    sys.exit(1)
