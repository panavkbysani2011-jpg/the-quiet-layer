import json

tactics = json.load(open('catalogue/tactics.json', encoding='utf-8'))['tactics']
print(f"Total tactics: {len(tactics)}")

# Check missing first_named
missing_fn = [t['id'] for t in tactics if t.get('first_named') is None]
print(f"Missing first_named ({len(missing_fn)}): {missing_fn[:10]}...")

# Check missing note
missing_note = [t['id'] for t in tactics if t.get('note') is None]
print(f"Missing note ({len(missing_note)}): {missing_note[:10]}...")

# Check missing ancestor
missing_anc = [t['id'] for t in tactics if t.get('ancestor') is None]
print(f"Missing ancestor ({len(missing_anc)}): {missing_anc}")

# Check missing scenario
missing_sc = [t['id'] for t in tactics if t.get('scenario') is None]
print(f"Missing scenario ({len(missing_sc)}): {missing_sc[:10]}...")
