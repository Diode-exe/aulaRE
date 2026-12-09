import hid

VID = 0x38A6
PID = 0x28F1

target_path = None
for dev in hid.enumerate(VID, PID):
    if dev['usage_page'] == 0xFFB0:
        target_path = dev['path']
        break

if not target_path:
    raise RuntimeError("Could not find IF:2 (UP:0xffb0)")

d = hid.device()
d.open_path(target_path)

key_byte_map = {}

for page in range(9):
    header = bytes([0x00, 0x05, 0x04, 0x00, page])  # Report ID 0x00 + 05 04 00 <page>
    leds_off = bytes([0x00, 0x00, 0x00, 0x00]) * 15
    d.write(header + leds_off)

# Send 9 pages (0x00 to 0x08) with leading Report ID 0x00 (65 bytes total!)
for page in range(9):
    header = bytes([0x00, 0x05, 0x04, 0x00, page])  # Report ID 0x00 + 05 04 00 <page>
    # green blue red
    # the 4 0xFF doesn't seem to do anything
    for b in range(15):
        full_leds = bytearray(15 * 4)
        full_leds[b * 4:b * 4 + 4] = bytes([0x00, 0xFF, 0x00, 0xFF])
        written = d.write(header + full_leds)
        which_key = input("Which key lit up? Press Enter for none ")
        if which_key:
            key_byte_map[which_key] = (page, b)
        else:
            key_byte_map[which_key] = None
    # print(f"Key byte map so far: {key_byte_map}")
        

    print(f"Page {page}: wrote {written} bytes")


d.close()
print(f"Final key byte map: {key_byte_map}")