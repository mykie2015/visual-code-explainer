# Visual Code Explainer

Interactive 3D visualization of code structure using pure Canvas API.

## Phase 1: Basic 3D Visualization ✅

A working demo that visualizes code structure as an interactive 3D graph.

### Features

- ✅ 3D code structure visualization
- ✅ Touch and mouse interaction (rotate, zoom)
- ✅ Pure Canvas API (no external dependencies)
- ✅ Mobile-optimized (iPhone 14 Pro)
- ✅ Contained layout (max 1200px)
- ✅ 60fps animation
- ✅ Pinch-to-zoom support

### Demo

Open `demo.html` in a browser to see the interactive visualization.

**Controls:**
- **Drag** to rotate the view
- **Pinch** (touch) or **scroll** (mouse) to zoom
- **Touch** gestures fully supported

### Technical Details

- Pure HTML/CSS/JavaScript
- Canvas 2D API with custom 3D projection
- No Three.js or external libraries
- Responsive design (works on mobile and desktop)
- 60fps animation loop

### Testing

```bash
python3 -m unittest test_visualizer.py -v
```

All 5 tests pass:
- Demo file exists
- Uses Canvas API
- No external dependencies
- Touch support enabled
- Contained layout (not fullscreen)

### Code Structure

The demo visualizes a sample code structure:
- `main()` → root function
- `init()`, `process()`, `render()` → child functions
- `loadData()`, `transform()`, `validate()` → leaf functions

Each node is color-coded and connected to show the call hierarchy.

### Next Steps (Phase 2)

- [ ] Add code parsing (analyze real code files)
- [ ] Support multiple languages (Python, JavaScript, etc.)
- [ ] Add interactive node details (click to see function code)
- [ ] Export visualization as image/video

---

**Status:** Phase 1 complete. Ready for Phase 2.
