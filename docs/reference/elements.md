# Element Reference

All elements are keyword-only dataclasses deriving from
`PymordialElement`. Labels are lowercased on creation. `position`,
`size`, and `og_resolution` (default `(1920, 1080)`) enable the scaling
API; `region` and `center` are computed properties.

## Base

::: pymordial.ui.element.PymordialElement

## Image

Template-matching element. `filepath` is required and resolved to an
absolute path; `confidence` must be between 0 and 1.

::: pymordial.ui.image.PymordialImage

## Text

OCR-backed element. `element_text` is required and lowercased;
`filepath` is optional and marks where a screenshot is saved.

::: pymordial.ui.text.PymordialText

## Pixel

Color-check element. `pixel_color` is an RGB tuple (each 0–255),
`tolerance` is a per-channel tolerance (0–255, default 0). Size is
always forced to `(1, 1)`.

::: pymordial.ui.pixel.PymordialPixel
