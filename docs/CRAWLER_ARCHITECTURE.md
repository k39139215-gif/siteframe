# Siteframe: Multi-Page Web Crawler & Figma Scenegraph Engine

## Architectural Differentiator
Unlike typical screenshot-to-design plugins that capture only a flat single-viewport raster image, Siteframe is an end-to-end design extraction pipeline:

1. **Deep Site Traversal**: Discovers and visits all internal domain routes using headless Playwright.
2. **Deterministic Layout Reconstruction**: Inlines computed CSS stylesheets into an indexed `styles-v1` table, preserving responsive flex and grid structures.
3. **Lossless Figma Serialization**: Directly emits native Figma JSON scenegraph nodes with editable typography and vector geometry.
