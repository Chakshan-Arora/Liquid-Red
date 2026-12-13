Examples
========

GUI Corridor
------------

Install ``LiquidRed[gui]`` to run the SDL2 example. It draws a corridor and a cube, and uses the window keyboard controls:

.. literalinclude:: ../examples/gui_corridor.py
   :language: python

.. _terminal-example:

Terminal Corridor
-----------------

Install ``LiquidRed`` to run the ASCII terminal version. It uses ``pynput`` for keyboard input:

.. literalinclude:: ../examples/terminal_corridor.py
   :language: python

Cube Geometry
-------------

The cube exposes vertices, edges, and faces so it can be rendered in either mode:

.. code-block:: python

   from LiquidRed.objects import Cube

   cube = Cube(size=2, cx=0, cy=0, cz=5)

   for v0, v1, v2, v3 in cube.faces:
       renderer.draw_plane(v0, v1, v2, v3)

   for i, j in cube.edges:
       renderer.draw_line(cube.vertices[i], cube.vertices[j])

Full Color
----------

Pass ``color=(r, g, b)`` to write directly to ``Renderer.color`` (``uint8`` array
of shape ``(H, W, 3)``) instead of mapping characters through ``Window.lut``:

.. code-block:: python

   import numpy as np
   from LiquidRed.camera import Camera
   from LiquidRed.geometry import Point3d
   from LiquidRed.grid import Renderer

   renderer = Renderer(Camera(position=(0, 0, -5), fov=75), np.array([0.0, 0.0, -1.0]), 192, 108)
   renderer.clear_grid(background=(20, 18, 58))
   renderer.draw_triangle(
       Point3d(-1, -1, 5), Point3d(1, -1, 5), Point3d(0, 1, 5),
       color=(220, 30, 40),
   )
   renderer.draw_plane_xz(-4, 4, 2, 10, 2, color=(80, 86, 96))

The ``color`` buffer uses ``H * W * 3`` bytes of memory (62,208 bytes at
192x108) and adds one vectorized masked assignment per primitive when
``color`` is given.
