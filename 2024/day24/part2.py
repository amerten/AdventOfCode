import itertools


def extract_nb(wires, letter):
   bits = ""
   i = 0
   while True:
      n = letter + ("0" if i < 10 else "") + str(i)
      if n in wires:
         bits += str(wires[n])
      else:
         break
      i += 1
   return int(bits[::-1], 2)


def my_hash(p1, p2, p3, p4):
   s1 = ''.join(sorted(p1))
   s2 = ''.join(sorted(p2))
   s3 = ''.join(sorted(p3))
   s4 = ''.join(sorted(p4))
   return hash(",".join(sorted([s1, s2, s3, s4])))


wires_og = {}
gates = set()
gates_filtered = set()
len_z = 0
for line in open(0).read().splitlines():
   if ':' in line:
      w, v = line.split(': ')
      wires_og[w] = int(v)
   elif '->' in line:
      w1, g, w2, o = line.replace('->', '').split()
      if w1 not in wires_og:
         wires_og[w1] = None
      if w2 not in wires_og:
         wires_og[w2] = None
      if o not in wires_og:
         wires_og[o] = None
      if o[0] == 'z':
         len_z += 1
      gates.add(line)
      if not o[0] == 'z':
         gates_filtered.add(line)

expected_output = extract_nb(wires_og, 'x') + extract_nb(wires_og, 'y')

tested = set()
for p1 in itertools.combinations(gates_filtered, 2):
   for p2 in itertools.combinations(gates_filtered - set(p1), 2):
      for p3 in itertools.combinations(gates_filtered - set(p1) - set(p2), 2):
         for p4 in itertools.combinations(gates_filtered - set(p1) - set(p2) - set(p3), 2):
            h = my_hash(p1, p2, p3, p4)
            if h in tested:
               continue
            tested.add(h)
            swaps = {}
            swaps[p1[0]] = p1[1].split()[-1]
            swaps[p1[1]] = p1[0].split()[-1]
            swaps[p2[0]] = p2[1].split()[-1]
            swaps[p2[1]] = p2[0].split()[-1]
            swaps[p3[0]] = p3[1].split()[-1]
            swaps[p3[1]] = p3[0].split()[-1]
            swaps[p4[0]] = p4[1].split()[-1]
            swaps[p4[1]] = p4[0].split()[-1]
            bits = [None] * len_z
            wires = wires_og.copy()
            while any(v is None for v in bits):
               has_changed = False
               for gate in gates:
                  w1, g, w2, o = gate.replace('->', '').split()
                  if gate in swaps:
                     o = swaps[gate]
                  if wires[w1] is not None and wires[w2] is not None and wires[o] is None:
                     has_changed = True
                     if g == 'AND':
                        wires[o] = wires[w1] and wires[w2]
                     elif g == 'OR':
                        wires[o] = wires[w1] or wires[w2]
                     else:
                        wires[o] = wires[w1] ^ wires[w2]
                     if o[0] == 'z':
                        bits[len(bits) - 1 - int(o[1:])] = wires[o]
               if not has_changed:
                  break
            # print(bits)
            if any(v is None for v in bits):
               continue
            # print(int(''.join(map(str, bits)), 2))
            if int(''.join(map(str, bits)), 2) == expected_output:
               print(','.join(sorted([x.split()[-1] for x in swaps.keys()])))
               break
