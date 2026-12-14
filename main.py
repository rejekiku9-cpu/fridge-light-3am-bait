#!/usr/bin/env python3
import os

def write_entry():
    content = "The last cold pizza slice at 3 a.m. — 'just checking it for mold.' At breakfast you'll blame your roommate. He left it as bait. I watched you take it, whole."
    os.makedirs('/output', exist_ok=True)
    with open('/output/entry.txt', 'w', encoding='utf-8') as f:
        f.write(content)
    assert len(content) <= 160
    print(len(content))

def main():
    write_entry()

if __name__ == '__main__':
    main()