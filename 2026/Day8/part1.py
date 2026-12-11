seed = "rhkgtncq"
start = 1320
length = 16
start += 100000000000000

i = 0
segment_length = 1
while len(seed) < start + length:
    new_segment = seed[i:i+segment_length]
    new_segment = new_segment[::-1]
    seed += new_segment
    i += 1
    segment_length += 1
    print(start - len(seed))

password = seed[start - 1: start - 1 + length]
print(password)