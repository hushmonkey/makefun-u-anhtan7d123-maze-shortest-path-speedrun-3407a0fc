#!/usr/bin/env python3

# This program outputs a one-line excuse for forgetting to reply.
# It must write to /output/entry.txt, which is checked by the judge.

excuse = "Sorry I was busy saving the world from a rogue AI, but I'll reply ASAP!"

# Write the excuse to the output file
with open('/output/entry.txt', 'w', encoding='utf-8') as f:
    f.write(excuse.strip())
