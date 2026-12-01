bots = {}
outputs = {}
instructions = {}

current_bot = 0
for line in open(0).read().splitlines():
   words = line.split()
   if words[0] == "value":
      val, bot = int(words[1]), int(words[5])
      if bot not in bots:
         bots[bot] = []
      bots[bot].append(val)
      if len(bots[bot]) == 2:
         current_bot = bot
   else:
      instructions[int(words[1])] = words[5:7] + words[10:12]

VAL_1, VAL_2 = 17, 61
while True:
   low, high = min(bots[current_bot]), max(bots[current_bot])
   if low == VAL_1 and high == VAL_2:
      print(current_bot)
      quit()
   low_t, low_i, high_t, high_i = instructions[current_bot]
   if low_t == "bot":
      if int(low_i) not in bots:
         bots[int(low_i)] = []
      bots[int(low_i)].append(low)
      if len(bots[int(low_i)]) == 2:
         current_bot = int(low_i)
   else:
      if int(low_i) not in outputs:
         outputs[int(low_i)] = []
      outputs[int(low_i)].append(low)
   if high_t == "bot":
      if int(high_i) not in bots:
         bots[int(high_i)] = []
      bots[int(high_i)].append(high)
      if len(bots[int(high_i)]) == 2:
         current_bot = int(high_i)
   else:
      if int(high_i) not in outputs:
         outputs[int(high_i)] = []
      outputs[int(high_i)].append(high)


