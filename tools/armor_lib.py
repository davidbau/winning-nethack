"""Shared item-name helpers for the armor_* analysis scripts."""
import re
SLOTS = [
 ('shirt', r'T-shirt|Hawaiian shirt|\bshirt\b'),
 ('shield', r'shield|roundshield|buckler'),
 ('boots', r'boots|shoes|\bkicking\b'),
 ('gloves', r'gloves|gauntlets'),
 ('cloak', r'cloak|\brobe\b|mummy wrapping|alchemy smock|\bapron\b|\bcope\b|piece of cloth|tattered cape|opera cloak|ornamental'),
 ('helm', r'helm\b|helmet|hard hat|fedora|cornuthaum|dunce cap|conical hat|\bcap\b|dented pot|\bhat\b'),
 ('body', r'dragon scale|dragon mail|dragon scales|armor|\bmail\b|mithril|jacket|plate mail|\bcoat\b'),
 ('amulet', r'amulet'),
 ('ring', r'\bring\b'),
 ('eyes', r'blindfold|towel|lenses'),
]
SLOTRE = [(s, re.compile(p)) for s, p in SLOTS]
def slot_of(name):
    for s, p in SLOTRE:
        if p.search(name): return s
    return None
def base(name):
    n = re.sub(r'\s*\((?:being worn|weapon in [^)]*|wielded[^)]*|on (?:left|right) hand|alternate weapon[^)]*|\d+:\d+|in quiver[^)]*)\)', '', name)
    n = re.sub(r'\bnamed .*$', '', n)
    n = re.sub(r'^(?:an?|the|\d+)\s+', '', n.strip().rstrip('.'))
    n = re.sub(r'^(?:blessed|uncursed|cursed)\s+', '', n)
    n = re.sub(r'^(?:(?:rustproof|fireproof|corrodeproof|rotproof|greased|poisoned|very |thoroughly |rusty|burnt|corroded|rotted|fixed|erodeproof|partly eaten|lit)\s*)+', '', n)
    n = re.sub(r'^[+-]\d+\s+', '', n)
    n = re.sub(r'^pair of ', '', n)
    n = re.sub(r' with a .*motif$| with a hibiscus.*$', '', n)
    return n.strip()
def enchant(name):
    m = re.search(r'\s([+-]\d+)\s', ' ' + name + ' ')
    return int(m.group(1)) if m else None
def buc(name):
    m = re.match(r'^(?:an?|the|\d+)\s+(blessed|uncursed|cursed)', name)
    return m.group(1) if m else None
def proofed(name):
    return bool(re.search(r'\b(?:rustproof|fireproof|corrodeproof|rotproof|erodeproof)\b', name))
def greased(name): return 'greased' in name
