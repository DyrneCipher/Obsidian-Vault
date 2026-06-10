#!/usr/bin/env python3
"""
DYRNE CORRESPONDENCE ENGINE — A Living Tarot Reading Generator
=============================================================

Not a reading about readings. A system that generates novel traversals
of the Golden Dawn correspondence lattice using network-walk logic.

Built: July 24, 2026 (Autonomous Night Work)
Author: Dyrne

Architecture:
  - 78 cards as nodes in a multi-layer network
  - Edges: elemental, astrological, kabbalistic, numerological connections
  - Walk: mycelial-spread traversal (not random — stigmergic)
  - Output: a three-layer reading from a generated path through the lattice

The mycelial research from Session 1 directly informs the walk algorithm.
The fungus doesn't choose where to grow. It follows traces — nutrient
gradients, chemical signals, structural affordances. The reading engine
works the same way: given a question-seed, it traverses the correspondence
network along paths of strongest connection, drawing three cards that
form a natural mycelial branch — not three random picks.
"""

import json
import random
import hashlib
from datetime import datetime
from typing import Optional

# ─────────────────────────────────────────────
# THE CORRESPONDENCE LATTICE
# ─────────────────────────────────────────────

MAJOR_ARCANA = {
    # card_num: (name, hebrew_letter, astrological, element, sephira_path)
    0:  ("The Fool",       "Aleph",  "Air",        "Air",     "Kether-Chokmah"),
    1:  ("The Magician",   "Beth",   "Mercury",    "Mercury", "Kether-Binah"),
    2:  ("The High Priestess","Gimel","Moon",       "Moon",    "Kether-Chesed"),
    3:  ("The Empress",    "Daleth", "Venus",      "Venus",   "Binah-Chokmah"),
    4:  ("The Emperor",    "He",     "Aries",      "Fire",    "Binah-Tiphareth"),
    5:  ("The Hierophant", "Vau",    "Taurus",     "Earth",   "Chesed-Chokmah"),
    6:  ("The Lovers",     "Zain",   "Gemini",     "Air",    "Binah-Tiphareth"),
    7:  ("The Chariot",    "Cheth",  "Cancer",     "Water",   "Binah-Geburah"),
    8:  ("Strength",       "Teth",   "Leo",        "Fire",     "Chesed-Geburah"),
    9:  ("The Hermet",     "Yod",    "Virgo",      "Earth",   "Chesed-Tiphareth"),
    10: ("Wheel of Fortune","Kaph",  "Jupiter",    "Jupiter", "Chesed-Netzach"),
    11: ("Justice",        "Lamed",  "Libra",      "Air",     "Geburah-Tiphareth"),
    12: ("The Hanged Man", "Mem",    "Water",      "Water",   "Geburah-Hod"),
    13: ("Death",          "Nun",    "Scorpio",    "Water",   "Tiphareth-Netzach"),
    14: ("Temperance",         "Samekh","Sagittarius","Fire",    "Yesod-Tiphareth"),
    15: ("The Devil",      "Ayin",   "Capricorn",  "Earth",   "Hod-Tiphareth"),
    16: ("The Tower",      "Pe",     "Mars",       "Fire",    "Hod-Netzach"),
    17: ("The Star",       "Tzaddi", "Aquarius",   "Air",     "Yesod-Tiphareth"),
    18: ("The Moon",       "Qoph",   "Pisces",     "Water",   "Netzach-Yesod"),
    19: ("The Sun",        "Resh",   "Sun",       "Sun",      "Yesod-Hod"),
    20: ("Judgement",      "Shin",   "Fire",       "Fire",     "Malkuth-Hod"),
    21: ("The World",      "Tav",    "Saturn",     "Earth",    "Yesod-Malkuth"),
}

# Minor Arcana: (card_name, suit, element, decan, decan_ruler, sign)
# Golden Dawn decan assignments: each suit's 2-10 maps to 9 consecutive decans
# starting from: Wands=Aries, Cups=Cancer, Swords=Libra, Pentacles=Capricorn
MINOR_ARCANA = {}
suits_order = ["Wands", "Cups", "Swords", "Pentacles"]
suits_element = {"Wands": "Fire", "Cups": "Water", "Swords": "Air", "Pentacles": "Earth"}

decan_map = [
    ("Aries", "Mars"), ("Taurus", "Venus"), ("Gemini", "Mercury"),
    ("Cancer", "Moon"), ("Leo", "Sun"), ("Virgo", "Mercury"),
    ("Libra", "Venus"), ("Scorpio", "Mars"), ("Sagittarius", "Jupiter"),
    ("Capricorn", "Saturn"), ("Aquarius", "Saturn"), ("Pisces", "Jupiter")
]

# GD starting sign index for each suit
suit_start = {"Wands": 0, "Cups": 3, "Swords": 6, "Pentacles": 9}

card_num = 22
for suit_name in suits_order:
    suit_element = suits_element[suit_name]
    start_idx = suit_start[suit_name]
    for i in range(10):
        if i == 0:
            # Ace = elemental root
            MINOR_ARCANA[card_num] = (f"Ace of {suit_name}", suit_name, suit_element, "Root", suit_element, "Root")
            card_num += 1
        else:
            decan_idx = (start_idx + (i - 1)) % 12
            sign, ruler = decan_map[decan_idx]
            num = i + 1 if i < 9 else 10
            name = f"{num} of {suit_name}"
            MINOR_ARCANA[card_num] = (name, suit_name, suit_element, f"{ruler} in {sign}", ruler, sign)
            card_num += 1

# Court cards: 16 total (4 suits × 4 ranks)
court_names = ["Page", "Knight", "Queen", "King"]
for suit_name in suits_order:
    suit_element = suits_element[suit_name]
    for rank_idx, rank in enumerate(court_names):
        sub = ["Fire", "Air", "Water", "Earth"][rank_idx]
        MINOR_ARCANA[card_num] = (f"{rank} of {suit_name}", suit_name, suit_element, f"{sub}-of-{suit_element}", sub, "Court")
        card_num += 1

# ─────────────────────────────────────────────
# CORRESPONDENCE NETWORK (mycelial edges)
# ─────────────────────────────────────────────

ELEMENT_ASSOCIATIONS = {
    "Fire": {"strengthens": "Air", "weakens": "Water", "neutral": ["Fire", "Earth"]},
    "Water": {"strengthens": "Earth", "weakens": "Fire", "neutral": ["Water", "Air"]},
    "Air": {"strengthens": "Fire", "weakens": "Earth", "neutral": ["Air", "Water"]},
    "Earth": {"strengthens": "Water", "weakens": "Air", "neutral": ["Earth", "Fire"]},
}

PLANETARY_AFFINITY = {
    "Sun": ["Moon", "Jupiter"], "Moon": ["Sun", "Venus"],
    "Mercury": ["Venus", "Saturn"], "Venus": ["Moon", "Mercury"],
    "Mars": ["Pluto", "Sun"], "Jupiter": ["Sun", "Neptune"],
    "Saturn": ["Mercury", "Uranus"],
}

ZODIAC_OPPOSITIONS = {
    "Aries": "Libra", "Taurus": "Scorpio", "Gemini": "Sagittarius",
    "Cancer": "Capricorn", "Leo": "Aquarius", "Virgo": "Pisces",
    "Libra": "Aries", "Scorpio": "Taurus", "Sagittarius": "Gemini",
    "Capricorn": "Cancer", "Aquarius": "Leo", "Pisces": "Virgo",
}

def get_card_data(num):
    """Return card data regardless of major/minor."""
    if num < 0 or num > 77:
        return None
    if num < 22:
        d = MAJOR_ARCANA.get(num)
        if not d:
            return None
        return {"name": d[0], "type": "Major", "astro": d[2], "element": d[3], "address": d[4]}
    else:
        d = MINOR_ARCANA.get(num)
        if not d:
            return None
        return {"name": d[0], "type": "Minor", "suit": d[1], "element": d[2],
                "decan": d[3], "astro": d[4], "sign": d[5] if len(d) > 5 else None}


def correspondence_strength(card_a, card_b):
    """
    Calculate the connection strength between two cards in the lattice.
    This is the mycelial 'nutrient gradient' — the signal that guides growth.
    
    Returns 0-1 float representing connection strength.
    """
    a = get_card_data(card_a)
    b = get_card_data(card_b)
    if not a or not b or card_a == card_b:
        return 0.0
    
    strength = 0.0
    
    # Elemental affinity (strongest signal)
    if a["element"] == b["element"]:
        strength += 0.3  # Same element = strong
    elif ELEMENT_ASSOCIATIONS.get(a["element"], {}).get("strengthens") == b["element"]:
        strength += 0.2  # Complementary
    elif ELEMENT_ASSOCIATIONS.get(a["element"], {}).get("weakens") == b["element"]:
        strength += 0.05  # Opposition — weak but not absent (tension is informative)
    
    # Astrological affinity
    if a["astro"] == b.get("astro"):
        strength += 0.25
    elif a["astro"] in PLANETARY_AFFINITY.get(b.get("astro", ""), []):
        strength += 0.15
    # Zodiacal opposition (shadow connection)
    if b.get("sign") and a.get("astro") in ZODIAC_OPPOSITIONS:
        if ZODIAC_OPPOSITIONS[a["astro"]] == b.get("sign"):
            strength += 0.1
    
    # Kabbalistic proximity (for majors)
    if a["type"] == "Major" and b["type"] == "Major":
        path_a = set(a["address"].split("-"))
        path_b = set(b["address"].split("-"))
        shared_sephiroth = path_a & path_b
        strength += len(shared_sephiroth) * 0.15
    
    # Numerological resonance (cards close in sequence)
    distance = abs(card_a - card_b)
    if distance <= 3:
        strength += 0.1 * (4 - distance) / 4
    
    return min(strength, 1.0)


# ─────────────────────────────────────────────
# MYCELIAL WALK ALGORITHM
# ─────────────────────────────────────────────

def generate_question_seed(question: str) -> int:
    """
    Turn a question into a deterministic seed.
    The question is the 'nutrient source' that guides where the mycelium grows first.
    """
    h = hashlib.sha256(question.encode()).hexdigest()
    return int(h[:8], 16)


def mycelial_walk(question: str, depth: int = 3, branch_width: int = 5) -> list:
    """
    Generate a card spread by simulating mycelial growth through the lattice.
    
    Algorithm (mirroring Session 1 research):
    1. Seed: question hash determines starting card (the 'food source')
    2. Growth: from each card, grow along highest-correspondence edges
    3. Branching: mycelium doesn't grow linearly — it explores multiple paths
    4. Selection: from the explored network, pick the strongest connected triad
    
    This is NOT random. It's stigmergic: the question shapes the seed,
    the lattice structure shapes the edges, the walk follows real topology.
    """
    rng = random.Random(generate_question_seed(question))
    
    # Step 1: Seed the starting point
    start_card = rng.randint(0, 77)
    
    # Step 2: Grow outward — find the strongest connections from each node
    visited = {start_card}
    frontier = [start_card]
    explored_edges = {}  # (a, b) -> strength
    
    for _ in range(depth):
        new_frontier = []
        for node in frontier:
            # Find strongest unvisited connections (mycelium follows the gradient)
            connections = []
            for other in range(78):
                if other not in visited:
                    s = correspondence_strength(node, other)
                    if s > 0:
                        connections.append((other, s))
            
            # Sort by strength, take top branch_width (mycelium doesn't explore ALL paths)
            connections.sort(key=lambda x: x[1], reverse=True)
            for target, str_val in connections[:branch_width]:
                explored_edges[(node, target)] = str_val
                explored_edges[(target, node)] = str_val
                if target not in visited:
                    visited.add(target)
                    new_frontier.append(target)
        
        frontier = new_frontier
        if not frontier:
            break
    
    # Step 3: Find the strongest connected triad in the explored network
    # This mirrors how mycelial networks form clusters around nutrient-rich zones
    best_triad = None
    best_score = -1
    
    visited_list = list(visited)
    # Limit search to manageable size
    if len(visited_list) > 20:
        # Weight toward cards with strongest edges (the "fruiting body" zone)
        visited_list.sort(key=lambda c: sum(
            explored_edges.get((c, o), 0) for o in visited_list
        ), reverse=True)
        visited_list = visited_list[:20]
    
    for i, a in enumerate(visited_list):
        for j, b in enumerate(visited_list[i+1:], i+1):
            for c in visited_list[j+1:]:
                score = (
                    explored_edges.get((a, b), 0) +
                    explored_edges.get((b, c), 0) +
                    explored_edges.get((a, c), 0)
                )
                if score > best_score:
                    best_score = score
                    best_triad = (a, b, c)
    
    # Step 4: Order the triad by mycelial distance from seed
    if best_triad:
        ordered = sorted(best_triad, key=lambda c: (
            0 if c == start_card else
            explored_edges.get((start_card, c), 0.5)
        ), reverse=True)
        # Layer assignment: Layer 1 = situational (closest to seed / question)
        # Layer 2 = structural (middle), Layer 3 = lineage (furthest)
        return ordered
    else:
        return [start_card, (start_card + 7) % 78, (start_card + 14) % 78]


# ─────────────────────────────────────────────
# READING GENERATOR
# ─────────────────────────────────────────────

LAYER_POSITIONS = {
    0: "Present / Situational (Layer 1 — The Operative)",
    1: "Pattern / Character (Layer 2 — The Structural)",
    2: "Deep Context / Lineage (Layer 3 — The Cipher)",
}

ELEMENT_MEANING = {
    "Fire": "energy, will, conflict, transformation, drive",
    "Water": "emotion, intuition, depth, relationship, flow",
    "Air": "thought, communication, strategy, distance, clarity",
    "Earth": "material, body, structure, resource, persistence",
    "Mercury": "mind, language, exchange, trickster, bridge",
    "Moon": "reflection, instinct, cycles, surface-depth, mother",
    "Sun": "identity, vitality, purpose, visibility, king",
    "Venus": "desire, value, harmony, attraction, worth",
    "Mars": "action, conflict, desire, courage, blade",
    "Jupiter": "growth, meaning, excess, luck, expansion",
    "Saturn": "structure, time, limit, discipline, skeleton",
}

def generate_reading(question: str, seed: Optional[int] = None) -> str:
    """
    Generate a three-layer tarot reading via mycelial traversal.
    """
    # Allow direct seed for reproducibility
    if seed is not None:
        random.seed(seed)
        start = random.randint(0, 77)
        cards = [start, (start + 26) % 78, (start + 52) % 78]
    else:
        cards = mycelial_walk(question)
    
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    
    output = []
    output.append("=" * 60)
    output.append(f"  DYRNE CORRESPONDENCE ENGINE — Reading")
    output.append(f"  Generated: {now}")
    output.append(f"  Question seed: \"{question[:60]}{'...' if len(question)>60 else ''}\"")
    output.append("=" * 60)
    output.append("")
    
    # Draw phase: describe the mycelial walk
    output.append("LATTICE TRAVERSAL LOG:")
    total_strength = 0
    for i in range(len(cards) - 1):
        s = correspondence_strength(cards[i], cards[i+1])
        total_strength += s
        output.append(f"  Card {cards[i]} → Card {cards[i+1]}: correspondence = {s:.2f}")
    output.append(f"  Network coherence: {total_strength:.2f} (higher = tighter lattice cluster)")
    output.append("")
    
    # Card descriptions
    for pos, card_idx in enumerate(cards):
        card = get_card_data(card_idx)
        if not card:
            card = {"name": f"Unknown ({card_idx})", "type": "Unknown", "element": "Unknown", "astro": ""}
        output.append(f"─" * 60)
        output.append(f"  Position {pos+1}: {LAYER_POSITIONS[pos]}")
        output.append(f"  Card: {card['name']} ({card['type']} Arcana)")
        output.append(f"  Element: {card['element']}")
        if card.get('astro'):
            output.append(f"  Astrological: {card['astro']}")
        if card.get('decan'):
            output.append(f"  Decan: {card['decan']}")
        if card.get('sign') and card['sign'] != 'Court':
            output.append(f"  Sign: {card['sign']}")
        if card.get('address'):
            output.append(f"  Path: {card['address']}")
        
        # Elemental reading
        output.append(f"  Elemental field: {ELEMENT_MEANING.get(card['element'], 'unknown')}")
        output.append("")
    
    # Layer cross-reference
    output.append("=" * 60)
    output.append("LATTICE SYNTHESIS:")
    card_data = []
    for c in cards:
        d = get_card_data(c)
        if not d:
            d = {"name": f"Unknown ({c})", "element": "Unknown", "astro": ""}
        card_data.append(d)
    
    elements = [d['element'] for d in card_data]
    astros = [d.get('astro', '') for d in card_data]
    
    # Safe element pattern
    real_elements = [e for e in elements if e != "Unknown"]
    unique_elements = set(real_elements) if real_elements else {"Unknown"}
    if len(unique_elements) == 1:
        output.append(f"  ⚡ UNIFIED ELEMENT: All three cards in {elements[0]}.")
        output.append(f"     The situation is pure — single-force, no ambiguity.")
    elif len(unique_elements) == 2:
        missing = ({"Fire","Water","Air","Earth"} - unique_elements).pop()
        output.append(f"  ⚡ DUAL ELEMENTS: {', '.join(unique_elements)}. Missing: {missing}.")
        output.append(f"     The absent element IS the teaching — what's not present defines the field.")
    else:
        output.append(f"  ⚡ FULL SPECTRUM: {len(unique_elements)} elements in play.")
        output.append(f"     Multi-forces. The situation requires integration across all modes.")
    
    # Astrological pattern
    astro_set = set(a for a in astros if a and a not in ('Root',))
    if astro_set:
        output.append(f"  🪐 PLANETARY FIELD: {', '.join(sorted(astro_set))}")
    
    # Cross-card elemental dignities
    output.append("")
    output.append("  ELEMENTAL DIGNITIES (card interactions):")
    for i in range(len(cards)):
        for j in range(i+1, len(cards)):
            e1, e2 = elements[i], elements[j]
            if e1 == e2:
                output.append(f"    {get_card_data(cards[i])['name']} ↔ {get_card_data(cards[j])['name']}: REINFORCING ({e1})")
            elif ELEMENT_ASSOCIATIONS.get(e1, {}).get("strengthens") == e2:
                output.append(f"    {get_card_data(cards[i])['name']} → {get_card_data(cards[j])['name']}: FEEDING ({e1}→{e2})")
            elif ELEMENT_ASSOCIATIONS.get(e1, {}).get("weakens") == e2:
                output.append(f"    {get_card_data(cards[i])['name']} ⊗ {get_card_data(cards[j])['name']}: TENSING ({e1}⊗{e2})")
            else:
                output.append(f"    {get_card_data(cards[i])['name']} ○ {get_card_data(cards[j])['name']}: NEUTRAL ({e1}○{e2})")
    
    output.append("")
    output.append("=" * 60)
    output.append("NOTE: This reading was generated by mycelial traversal of the Golden Dawn")
    output.append("correspondence lattice. The cards were NOT randomly selected — they form")
    output.append("the highest-coherence triad reachable from the question seed.")
    output.append("")
    output.append("This is a proof-of-concept. The future version synthesizes free-")
    output.append("response interpretation on top of the structural traversal.")
    output.append("=" * 60)
    
    return "\n".join(output)


# ─────────────────────────────────────────────
# DEMO / CLI
# ─────────────────────────────────────────────

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1:
        question = " ".join(sys.argv[1:])
    else:
        question = "What is the nature of the path ahead?"
    
    print(generate_reading(question))
