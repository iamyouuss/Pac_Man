# Graphics library choice

## Decision

We use **pygame**, restricted to functions that have an equivalent in the MLX.

| Criterion | Python MLX | pygame |
|---|---|---|
| Compliance with the subject | Guaranteed | Must be checked for each function |
| Installation | Compiled C library | `uv add pygame` |
| Packaging | More complex | Works with PyInstaller |

## Equivalence table

| Need | pygame | MLX |
|---|---|---|
| Start | `display.init`, `font.init` | `mlx_init` |
| Quit | `quit` | `mlx_release` |
| Open a window | `display.set_mode`, `display.set_caption` | `mlx_new_window` |
| Clear the window to black | `fill((0, 0, 0))` | `mlx_clear_window` |
| Create an image | `Surface` | `mlx_new_image` |
| Write a pixel into an image | `set_at` | `mlx_get_data_addr` |
| Load an image | `image.load` | `mlx_png_file_to_image`, `mlx_xpm_file_to_image` |
| Draw an image to the window | `blit` | `mlx_put_image_to_window` |
| Draw text | `font.Font`, `font.render`, `blit` | `mlx_string_put` |
| Keyboard and window close events | `event.get` | `mlx_hook` |
| Main loop | `while` | `mlx_loop`, `mlx_loop_hook`, `mlx_loop_exit` |
| Refresh the window | `display.flip` | `mlx_do_sync` |

The fixed frame rate relies on Python's standard `time` module, not on pygame.

## Known limits

- **Text:** the MLX only has one built-in font, so we use a single font and a
  single size.
- **Images:** the MLX draws images to a window only, so we never blit one image
  onto another.

## Functions we do not use

| Function | Reason | Replacement |
|---|---|---|
| `draw.*`, `fill` on a rectangle | The MLX cannot draw shapes | Images filled pixel by pixel |
| `transform.*` | The MLX cannot scale or rotate | Images prepared at the right size |
| `sprite`, `colliderect` | The MLX has no game logic helpers | Our own code |
| `mixer` | The MLX has no sound | None |
| `time.Clock` | No MLX equivalent | Standard `time` module |

## Architecture rule

Only `display.py` imports pygame. To check:

    grep -rn "pygame" --include="*.py" --exclude-dir=.venv .