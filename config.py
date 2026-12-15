import numpy as np

WORKING_DIR = "."

block_height = -45

# change port using ls dev/tty*
default_port="/dev/tty.usbmodem14301"

#  3x3 affine matrix for pixel -> robot (X,Y)
M = np.array([
     [6.00650232e-03 ,-4.84214952e-01,  4.25653329e+02],
     [-4.69079919e-01  ,3.74996755e-03,  1.43349575e+02]
], dtype=np.float64)

""" new matrix to try and change furthermost right values if needed (change in .10s)
M = np.array([
      [ 1.80326677e-03, -1.80890702e-01,  3.88520131e+02],
    [-1.76663502e-01,  3.41712348e-03,  1.50170637e+02]
], dtype=np.float64)
"""
                 
z_above = 100           # safe travel height (e.g. 100)
z_table = -56           # Z at table contact

# change the height and length
block_height_mm = 10   # block physical thickness
block_length_mm = 12   # block physical length

stack_delta_mm = 10    # extra height when stacking (to avoid collision)
side_offset_mm = 10    # extra XY gap when placing beside

# change camera capture time if needed 
capture_wait_time = 10
camera_index = 0