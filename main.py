import hid
import time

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

page_byte_map = {'Esc': (0, 0), 'F1': (0, 1), 'F2': (0, 2), 'F3': (0, 3), 'F4': (0, 4), 'F5': (0, 5), 'F6': (0, 6), 'F7': (0, 7), 'F8': (0, 8), 'F9': (0, 9), 'F10': (0, 10), 'F11': (0, 11), 'F12': (0, 12), 'Home': (0, 13), 'End': (0, 14), '': None, '`': (1, 6), '1': (1, 7), '2': (1, 8), '3': (1, 9), '4': (1, 10), '5': (1, 11), '6': (1, 12), '7': (1, 13), '8': (1, 14), '9': (2, 0), '0': (2, 1), '-': (2, 2), '=': (2, 3), 'Backspace': (2, 4), 'Delete': (2, 5), 'Tab': (2, 12), 'q': (2, 13), 'w': (2, 14), 'e': (3, 0), 'r': (3, 1), 't': (3, 2), 'y': (3, 3), 'u': (3, 4), 'i': (3, 5), 'o': (3, 6), 'p': (3, 7), '[': (3, 8), ']': (3, 9), '\\': (3, 10), 'Page Up': (3, 11), 'Caps Lock': (4, 3), 'a': (4, 4), 's': (4, 5), 'd': (4, 6), 'f': (4, 7), 'g': (4, 8), 'h': (4, 9), 'j': (4, 10), 'k': (4, 11), 'l': (4, 12), ';': (4, 13), "'": (4, 14), 'Enter': (5, 1), 'Page Down': (5, 2), 'Shift': (5, 9), 'z': (5, 11), 'x': (5, 12), 'c': (5, 13), 'v': (5, 14), 'b': (6, 0), 'n': (6, 1), 'm': (6, 2), ',': (6, 3), '.': (6, 4), '/': (6, 5), 'Shift Right': (6, 6), 'Up Arrow': (6, 7), 'Ctrl': (7, 0), 'Windows': (7, 1), 'Alt': (7, 2), 'Space1': (7, 4), 'Space2': (7, 5), 'Space3': (7, 6), 'Space4': (7, 7), 'Space5': (7, 8), 'Fn': (7, 9), 'Ctrl Right': (7, 10), 'Left Arrow': (7, 12), 'Down Arrow': (7, 13), 'Right Arrow': (7, 14)}

# keys_to_flash = input("Which keys to light up (comma separated) ").split(',')

# for key in keys_to_flash:
#     if key in page_byte_map:
#         page, byte = page_byte_map[key]
#         header = bytes([0x00, 0x05, 0x04, 0x00, page])
#         leds_off = bytes([0x00, 0x00, 0x00, 0x00]) * 15
#         leds_on = bytearray(leds_off)
#         leds_on[byte * 4:byte * 4 + 4] = bytes([0x00, 0xFF, 0x00, 0xFF])
#         d.write(header + leds_on)



# for key, value in page_byte_map.items():
#     for current_page in range(9):
#         header = bytes([0x00, 0x05, 0x04, 0x00, current_page])  # Report ID 0x00 + 05 04 00 <page>
#         if value is not None:
#             page, byte = value
#             if page == current_page:
#                 leds_off = bytes([0x00, 0x00, 0x00, 0x00]) * 15
#                 leds_on = bytearray(leds_off)
#                 leds_on[byte * 4:byte * 4 + 4] = bytes([0x00, 0xFF, 0x00, 0xFF])
#                 d.write(header + leds_on)
#                 print(f"Flashed key {key} on page {current_page}")
#     time.sleep(0.25)
#     for page in range(9):
#         header = bytes([0x00, 0x05, 0x04, 0x00, page])  # Report ID 0x00 + 05 04 00 <page>
#         leds_off = bytes([0x00, 0x00, 0x00, 0x00]) * 15
#         d.write(header + leds_off)


# if key in page_byte_map and page_byte_map[key] is not None:
#     page, byte = page_byte_map[key]
#     if page == current_page:
#         leds_off = bytes([0x00, 0x00, 0x00, 0x00]) * 15
#         leds_on = bytearray(leds_off)
#         leds_on[byte * 4:byte * 4 + 4] = bytes([0x00, 0xFF, 0x00, 0xFF])
#         d.write(header + leds_on)
#         time.sleep(1)
    # leds_off = bytes([0x00, 0x00, 0x00, 0x00]) * 15
    # leds_on = bytearray(leds_off)
    # leds_on[byte * 4:byte * 4 + 4] = bytes([0x00, 0xFF, 0x00, 0xFF])
    # d.write(header + leds_on)


# Send 9 pages (0x00 to 0x08) with leading Report ID 0x00 (65 bytes total!)
for page in range(9):
    header = bytes([0x00, 0x05, 0x04, 0x00, page])  # Report ID 0x00 + 05 04 00 <page>
    # green blue red
    # the 4 0xFF doesn't seem to do anything
    for b in range(15):
        full_leds = bytearray(15 * 4)
        full_leds[b * 4:b * 4 + 4] = bytes([0x00, 0xFF, 0x00, 0xFF])
        written = d.write(header + full_leds)
        which_key = input("Which key lit up? ")
        if which_key:
            key_byte_map[which_key] = (page, b)
        else:
            key_byte_map[which_key] = None
            print(f"No key entered for page {page}, byte {b}")
    # print(f"Key byte map so far: {key_byte_map}")


    print(f"Page {page}: wrote {written} bytes")


d.close()
print(f"Final key byte map: {key_byte_map}")