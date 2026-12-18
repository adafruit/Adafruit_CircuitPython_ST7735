# SPDX-FileCopyrightText: 2021 ladyada for Adafruit Industries
# SPDX-License-Identifier: MIT

"""
This test will initialize the display using displayio
and draw a solid red background
"""

import sys

import board
import displayio
import fourwire
import supervisor

from adafruit_st7735 import ST7735

# Release any display and its resources kept from an earlier run.
if sys.implementation.version[0] < 11:
    displayio.release_displays()
elif supervisor.runtime.display:
    supervisor.runtime.display.deinit()

spi = board.SPI()
tft_cs = board.D5
tft_dc = board.D6

display_bus = fourwire.FourWire(spi, command=tft_dc, chip_select=tft_cs, reset=board.D9)

display = ST7735(display_bus, width=128, height=128)
# Show the REPL and errors on this display.
if sys.implementation.version[0] >= 11:
    supervisor.runtime.display = display

# Make the display context
splash = displayio.Group()
display.root_group = splash

color_bitmap = displayio.Bitmap(128, 128, 1)
color_palette = displayio.Palette(1)
color_palette[0] = 0xFF0000

bg_sprite = displayio.TileGrid(color_bitmap, pixel_shader=color_palette, x=0, y=0)
splash.append(bg_sprite)

while True:
    pass
