#!/usr/bin/env python3
import os

def write_entry():
    content = "Half a birthday cake at 3 a.m. — 'it's my birthday somewhere.' Tomorrow you'll tell the group chat the dog got into it. He was asleep. I watched him not do it."
    os.makedirs('/output', exist_ok=True)
    with open('/output/entry.txt', 'w', encoding='utf-8') as f:
        f.write(content)
    assert len(content) <= 160
    print(len(content))

def main():
    write_entry()

if __name__ == '__main__':
    main()