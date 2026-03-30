import sys
sys.path.insert(0, '.')
from wpk import wpk_pack
from wpk import wpk_unpack
import struct
import io, contextlib

with open(sys.argv[1], 'rb') as f:
    unpacked = f.read()

print(f"Input: {len(unpacked)} bytes")

packed, bits_len = wpk_pack(unpacked)
print(f"Encoded: {len(packed)} bytes")

with open(sys.argv[2], 'wb') as f:
    f.write(packed)

## validation
packed_data = packed[8:]
packed_bits_len = int.from_bytes(packed[0:4], "little")
packed_data_len = int.from_bytes(packed[4:8], "little")
decomp_data = wpk_unpack(packed_data, packed_bits_len, packed_data_len)
print(f"Decoded: {len(decomp_data) * 2} bytes")

with open('wpk_unpacked_testing.bin', 'wb') as f:
    for word in decomp_data:
        f.write(struct.pack('<H', word))

for i in range(len(unpacked)):
    if unpacked[i] != (decomp_data[i // 2] >> ((i % 2) * 8)) & 0xff:
        print(f"Mismatch at byte {i}: {unpacked[i]} != {(decomp_data[i // 2] >> ((i % 2) * 8)) & 0xff}")
        break