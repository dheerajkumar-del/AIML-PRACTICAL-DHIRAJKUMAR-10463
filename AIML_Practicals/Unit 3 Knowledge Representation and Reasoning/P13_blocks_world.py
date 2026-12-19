"""Practical 13: Blocks World - represent state with on / clear / on_table and validate it."""

class BlocksWorld:
    def __init__(self, blocks, on=None, on_table=None):
        self.blocks = set(blocks)
        self.on = set(on or [])                # (X, Y): X is on Y
        self.on_table = set(on_table or [])    # X is on the table

    def clear(self, x):
        """x is clear if nothing is on top of it."""
        return not any(y == x for (_, y) in self.on)

    def is_valid(self):
        errors = []
        for b in self.blocks:
            supports = [y for (x, y) in self.on if x == b]
            places = len(supports) + (1 if b in self.on_table else 0)
            if places != 1:
                errors.append(f"{b} must be on exactly one thing (found {places})")
        for y in self.blocks:
            above = [x for (x, yy) in self.on if yy == y]
            if len(above) > 1:
                errors.append(f"{y} has more than one block on it: {sorted(above)}")
        for (x, y) in self.on:
            if x == y:
                errors.append(f"{x} cannot be on itself")
        # cycle check
        for b in self.blocks:
            seen, cur = set(), b
            while True:
                nxt = [y for (x, y) in self.on if x == cur]
                if not nxt: break
                cur = nxt[0]
                if cur in seen or cur == b:
                    errors.append(f"cycle detected involving {b}"); break
                seen.add(cur)
        return (len(errors) == 0), sorted(set(errors))

    def move(self, x, dest):
        """Move block x onto dest (a block or 'table'). Returns True if legal."""
        if not self.clear(x): return False
        if dest != 'table' and (not self.clear(dest) or dest == x): return False
        self.on = {(a, b) for (a, b) in self.on if a != x}
        self.on_table.discard(x)
        if dest == 'table': self.on_table.add(x)
        else: self.on.add((x, dest))
        return True

    def show(self):
        print("  on      :", sorted(self.on))
        print("  on_table:", sorted(self.on_table))
        print("  clear   :", sorted(b for b in self.blocks if self.clear(b)))

print("State 1: A on B, B on C, C on table")
w = BlocksWorld("ABC", on=[("A","B"),("B","C")], on_table=["C"])
w.show(); print("  valid? ->", w.is_valid())

print("\nMove A to table:", w.move("A", "table")); w.show()
print("Move B onto A  :", w.move("B", "A")); w.show()
print("Move C onto A  (A is not clear):", w.move("C", "A"))
print("  valid? ->", w.is_valid())

print("\nState 2 (invalid): A on B and C on B")
w2 = BlocksWorld("ABC", on=[("A","B"),("C","B")], on_table=["B"])
print("  valid? ->", w2.is_valid())

print("\nState 3 (invalid): A on B, B on A")
w3 = BlocksWorld("AB", on=[("A","B"),("B","A")])
print("  valid? ->", w3.is_valid())
