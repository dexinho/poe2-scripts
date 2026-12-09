from __future__ import annotations
import pyautogui, pyperclip
import re
from utility.delay import sleep
import re
from dataclasses import dataclass, field, asdict
from typing import Any, Iterable, Optional

SEP = re.compile(r"^-{3,}\s*$", re.M)
HEADER_RE = re.compile(r"^\{\s*(.*?)\s*\}$")
NUM_RE = re.compile(r"([+-])?(\d+(?:\.\d+)?)(?:\((\d+(?:\.\d+)?)-(\d+(?:\.\d+)?)\))?")
TIER_RE = re.compile(r"\(Tier:\s*(\d+)\)")
NAME_RE = re.compile(r'"([^"]*)"')
PRICE_RE = re.compile(r"~(b/o|price)\s+([\d.]+)\s+(\S+)", re.I)
KV_RE = re.compile(r"^([^:{}]+?):\s*(.+)$")
DASH = " — "

# Status lines that sit alone in their own block. Extend via parse_item_data(extra_flags=[...]).
KNOWN_FLAGS = {
    "fractured item", "corrupted", "sanctified", "mirrored", "unidentified",
    "synthesised item", "split", "unmodifiable", "twice corrupted", "foulborn",
}
# Mod header words describing the *kind* of mod; everything else = source (fractured, crafted...)
MOD_KINDS = {"prefix", "suffix", "implicit", "enhancement", "unique", "rune", "socket"}
# Text blocks starting with these are usage instructions, not flavour text
INSTRUCTION_PREFIXES = ("place into", "right click", "right-click", "shift click",
                        "can be", "travel to", "use ", "give ")


def _num(s: str):
    f = float(s)
    return int(f) if f.is_integer() else f


@dataclass
class Value:
    value: float
    min: Optional[float] = None
    max: Optional[float] = None

    @property
    def is_max_roll(self): return self.max is not None and self.value >= self.max
    @property
    def roll_percent(self):
        if self.min is None or self.max is None or self.max == self.min:
            return None
        return round((self.value - self.min) / (self.max - self.min) * 100, 1)


@dataclass
class Modifier:
    kind: str                                            # prefix / suffix / implicit / enhancement ...
    lines: list[str] = field(default_factory=list)       # clean mod text lines
    name: Optional[str] = None                           # "Countess'", "of Battle"
    tier: Optional[int] = None
    sources: list[str] = field(default_factory=list)     # fractured / crafted / desecrated ...
    tags: list[str] = field(default_factory=list)        # Damage, Attack, Cold, Resistance ...
    boost_pct: Optional[float] = None                    # "68% Increased" in header (quality boost)
    notes: list[str] = field(default_factory=list)       # per-line notes, e.g. "Unscalable Value"
    values: list[Value] = field(default_factory=list)
    template: list[str] = field(default_factory=list)    # lines with numbers replaced by '#'

    @property
    def text(self) -> str: return " / ".join(self.lines)
    @property
    def is_fractured(self): return "fractured" in self.sources
    @property
    def is_crafted(self): return "crafted" in self.sources
    @property
    def is_desecrated(self): return "desecrated" in self.sources
    @property
    def is_unscalable(self): return any("unscalable" in n.lower() for n in self.notes)
    def has_source(self, s: str): return s.lower() in self.sources
    def has_tag(self, t: str): return t.lower() in (x.lower() for x in self.tags)


@dataclass
class Item:
    item_class: Optional[str] = None
    rarity: Optional[str] = None
    name: Optional[str] = None
    base_type: Optional[str] = None
    item_level: Optional[int] = None
    quality: Optional[dict] = None                       # {"type": "Cold Modifiers", "value": 43, ...}
    requirements: dict[str, Any] = field(default_factory=dict)
    properties: dict[str, dict] = field(default_factory=dict)   # any other "Key: Value" line
    modifiers: list[Modifier] = field(default_factory=list)
    granted_skills: list[str] = field(default_factory=list)
    flags: list[str] = field(default_factory=list)       # Corrupted, Sanctified, Fractured Item ...
    flavour_text: list[str] = field(default_factory=list)
    instructions: list[str] = field(default_factory=list)
    price: Optional[dict] = None
    note: Optional[str] = None
    raw_extra: list[str] = field(default_factory=list)   # anything unrecognised

    # --- flags ----------------------------------------------------------
    def has_flag(self, name: str) -> bool:
        return name.lower() in (f.lower() for f in self.flags)
    @property
    def is_corrupted(self): return self.has_flag("corrupted")
    @property
    def is_sanctified(self): return self.has_flag("sanctified")
    @property
    def is_mirrored(self): return self.has_flag("mirrored")
    @property
    def is_fractured(self):
        return self.has_flag("fractured item") or any(m.is_fractured for m in self.modifiers)

    # --- modifiers ------------------------------------------------------
    def mods_of(self, kind: str) -> list[Modifier]:
        return [m for m in self.modifiers if m.kind == kind.lower()]
    @property
    def prefixes(self): return self.mods_of("prefix")
    @property
    def suffixes(self): return self.mods_of("suffix")
    @property
    def implicits(self): return self.mods_of("implicit")
    @property
    def enhancements(self): return self.mods_of("enhancement")
    @property
    def explicits(self): return [m for m in self.modifiers if m.kind in ("prefix", "suffix")]

    def find_mods(self, text: str) -> list[Modifier]:
        t = text.lower()
        return [m for m in self.modifiers if t in m.text.lower()]

    def mods_with_source(self, source: str) -> list[Modifier]:
        return [m for m in self.modifiers if m.has_source(source)]

    def to_dict(self) -> dict:
        d = asdict(self)
        d["is_corrupted"], d["is_sanctified"] = self.is_corrupted, self.is_sanctified
        d["is_mirrored"], d["is_fractured"] = self.is_mirrored, self.is_fractured
        return d


# ----------------------------------------------------------------------
def _parse_mod_header(inner: str) -> Modifier:
    parts = [p.strip() for p in inner.split("—")]
    main, rest = parts[0], parts[1:]
    tier = TIER_RE.search(main)
    name = NAME_RE.search(main)
    clean = NAME_RE.sub("", TIER_RE.sub("", main))
    words = [w.lower() for w in clean.split() if w.lower() != "modifier"]
    kind = next((w for w in words if w in MOD_KINDS), None) or (words[-1] if words else "unknown")
    sources = [w for w in words if w != kind]
    tags, boost = [], None
    for r in rest:
        m = re.fullmatch(r"(\d+(?:\.\d+)?)%\s*increased", r, re.I)
        if m:
            boost = _num(m.group(1))
        else:  # "Damage, Attack, Critical" -> separate tags
            tags.extend(t.strip() for t in r.split(",") if t.strip())
    return Modifier(kind=kind, name=name.group(1) if name else None,
                    tier=int(tier.group(1)) if tier else None,
                    sources=sources, tags=tags, boost_pct=boost)


def _fill_values(mod: Modifier):
    for line in mod.lines:
        def repl(m):
            sign, val, lo, hi = m.groups()
            v = _num(val)
            mod.values.append(Value(-v if sign == "-" else v,
                                    _num(lo) if lo else None, _num(hi) if hi else None))
            return "+#" if sign == "+" else "#"
        mod.template.append(NUM_RE.sub(repl, line))


def _parse_modifier_block(lines: list[str], item: Item):
    current: Optional[Modifier] = None
    def close():
        if current:
            _fill_values(current)
            item.modifiers.append(current)
    for ln in lines:
        h = HEADER_RE.match(ln)
        if h:
            close()
            current = _parse_mod_header(h.group(1))
        elif current:
            text, *notes = [p.strip() for p in ln.split(DASH)]   # "... — Unscalable Value"
            current.lines.append(text)
            current.notes.extend(notes)
        else:
            item.raw_extra.append(ln)
    close()


def _parse_kv_block(lines: list[str], item: Item) -> bool:
    if not all(KV_RE.match(l) for l in lines):
        return False
    for ln in lines:
        key, val = (g.strip() for g in KV_RE.match(ln).groups())
        low = key.lower()
        if low == "item class": item.item_class = val
        elif low == "rarity": item.rarity = val
        elif low == "item level":
            item.item_level = int(val) if val.isdigit() else None
        elif low == "requires":
            for part in val.split(","):
                m = re.match(r"\s*(?:(Level)\s+(\d+)|(\d+)\s+(\w+))", part)
                if m:
                    item.requirements[m.group(1) or m.group(4)] = int(m.group(2) or m.group(3))
        elif low == "note":
            item.note = val
            p = PRICE_RE.search(val)
            if p:
                item.price = {"type": p.group(1).lower(), "amount": _num(p.group(2)),
                              "currency": p.group(3)}
        elif low == "grants skill":
            item.granted_skills.append(val)
        else:
            augmented = "(augmented)" in val
            clean = val.replace("(augmented)", "").strip()
            nums = [_num(n.group(2)) for n in NUM_RE.finditer(clean)]
            item.properties[key] = {"raw": clean, "augmented": augmented, "numbers": nums}
            q = re.fullmatch(r"Quality(?:\s*\((.*)\))?", key, re.I)
            if q:
                item.quality = {"type": q.group(1), "value": nums[0] if nums else None,
                                "augmented": augmented}
    return True


def parse_item_data(text: str, extra_flags: Iterable[str] = ()) -> Item:
    flags_known = KNOWN_FLAGS | {f.lower() for f in extra_flags}
    item = Item()
    blocks = [[l.strip() for l in b.strip().splitlines() if l.strip()]
              for b in SEP.split(text.strip().replace("\r\n", "\n"))]
    blocks = [b for b in blocks if b]
    if not blocks:
        return item

    head = blocks.pop(0)
    names = []
    for ln in head:
        m = KV_RE.match(ln)
        if m and m.group(1).strip().lower() in ("item class", "rarity"):
            _parse_kv_block([ln], item)
        else:
            names.append(ln)
    if len(names) >= 2: item.name, item.base_type = names[0], names[1]
    elif names: item.base_type = names[0]      # normal / magic items have a single name line

    for b in blocks:
        if any(HEADER_RE.match(l) for l in b):
            _parse_modifier_block(b, item)
        elif all(l.lower() in flags_known for l in b):
            item.flags.extend(b)
        elif _parse_kv_block(b, item):
            pass
        else:
            for l in b:
                if l.lower() in flags_known: item.flags.append(l)
                elif l.lower().startswith(INSTRUCTION_PREFIXES): item.instructions.append(l)
                else: item.flavour_text.append(l)
    return item


def get_copied_item_data():
  
    pyperclip.copy("")

    with pyautogui.hold("ctrl"):
        sleep(0.02)
        pyautogui.press("c")
        sleep(0.05)

    item_data = pyperclip.paste()

    return item_data


def _to_number(s):
    s = re.sub(r"[,\s]", "", s)
    return float(s) if "." in s else int(s)


def parse_currency_data(copied_item_data):
    """Parse pasted item text into a dict. Missing fields are None / empty."""
    if not copied_item_data:
        return None

    text = copied_item_data.replace("\r\n", "\n")
    sections = [
        [line.strip() for line in block.split("\n") if line.strip()]
        for block in re.split(r"\n-{4,}\n", text)
    ]
    sections = [s for s in sections if s]

    data = {
        "item_class": None,
        "rarity": None,
        "name": None,  # 'omen_of_sinistral_necromancy'
        "display_name": None,  # 'Omen of Sinistral Necromancy'
        "stack_size": None,  # current amount
        "max_stack_size": None,
        "properties": {},  # every other "Key: value" line
        "description": [],  # free text lines (effects, usage, flavour)
    }

    for index, section in enumerate(sections):
        for line in section:
            kv = re.match(r"^([A-Za-z][A-Za-z '\-]*?):\s*(.*)$", line)

            if kv:
                key, value = kv.group(1), kv.group(2)

                if key == "Item Class":
                    data["item_class"] = value
                elif key == "Rarity":
                    data["rarity"] = value
                elif key == "Stack Size":
                    m = re.fullmatch(r"([\d,\.\s]+?)\s*/\s*([\d,\.\s]+)", value)
                    if m:
                        data["stack_size"] = _to_number(m.group(1))
                        data["max_stack_size"] = _to_number(m.group(2))
                else:
                    data["properties"][key] = value
            elif index == 0 and data["display_name"] is None:
                # first non-key line in the header section is the item name
                data["display_name"] = line
            else:
                data["description"].append(line)

    if data["display_name"]:
        cleaned = re.sub(r"[^\w\s]", "", data["display_name"].lower()).strip()
        data["name"] = re.sub(r"\s+", "_", cleaned)

    return data


def get_currency_stack_size(copied_item_data):
    return (parse_currency_data(copied_item_data) or {}).get("stack_size") or 0


def get_currency_name(copied_item_data):
    return (parse_currency_data(copied_item_data) or {}).get("name")

def get_item_class(copied_item_data):
    parsed_data = parse_item_data(copied_item_data)
 
    if not parsed_data:
        print('no parsed data...')
        return None
    
    return parsed_data.item_class 