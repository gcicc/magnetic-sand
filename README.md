# Magnetic Sand

**Iron filing field simulation** — Place magnets anywhere, watch filings align to field lines in real-time.

🔴 **Red = North Pole** | 🔵 **Cyan = South Pole**

## Features

- **Full-screen interactive Canvas** with ~6000 animated particles (iron filings)
- **Tap to place magnets** — up to 6 at once
- **Drag to move** — filings realign in real-time (60 FPS)
- **Double-tap to flip polarity** — reverse North/South poles
- **Long-press to delete** — remove unwanted magnets
- **4 Color themes** — Classic, Blueprint, Gold, X-Ray
- **Field line visualization** — toggle smooth curved lines
- **6 Presets** — Single dipole, attracting pair, repelling pair, quadrupole, ring
- **Shake device** to scatter filings and watch them resettle
- **Offline-first PWA** — works without network

## Technical

### Magnetic Field Simulation
- Dipole moment formula: **B = (μ₀/4π) × (3(m·r)r/r⁵ − m/r³)**
- Field strength sums from all magnets
- Particles orient along local field direction (angle = atan2(By, Bx))
- Particles drift toward higher field areas (attraction to poles)
- Damping smooths motion and causes settling

### Physics Parameters
- Particle alignment: 0.15 (interpolation to target angle)
- Field drift force: 0.08 (attraction toward poles)
- Velocity damping: 0.92 (per frame)
- Particle density: ~6000 filings

### Performance
- 60 FPS target on modern devices
- Optimized Canvas rendering (no overdraw)
- Single-file deployment (no build step)
- ~26 KB minified HTML (all code + styles inline)

## Install & Run

### Local Testing
```bash
# Start a local server
python3 -m http.server 8000

# Visit http://localhost:8000
# Add to home screen on iPhone for PWA mode
```

### Deployment
Live at: **https://gcicc.github.io/magnetic-sand/**

Deployed via GitHub Pages (automatic on push to `master`).

## Usage

| Action | Behavior |
|--------|----------|
| **Tap empty area** | Place new magnet |
| **Drag magnet** | Reposition (filings follow) |
| **Double-tap magnet** | Flip polarity |
| **Long-press magnet** | Delete |
| **Shake device** | Scatter filings randomly |
| **Color buttons** | Switch theme |
| **Field Lines** | Show/hide visualization |
| **Presets** | Load canned configurations |
| **Clear** | Remove all magnets |

## Design

- **Colors**: Dark theme (GitHub dark mode palette)
  - Background: `#0d1117`
  - Accent: `#c4a882` (warm gold)
  - North: `#ff6b6b` (red)
  - South: `#4ecdc4` (cyan)
- **Fonts**: Cormorant Garamond (display) + Inter (body)
- **Icons**: 192px and 512px PWA icons with field line pattern

## Files

| File | Purpose |
|------|---------|
| `index.html` | Single-file complete app |
| `manifest.json` | PWA metadata |
| `sw.js` | Service worker (offline caching) |
| `generate-icons.py` | Icon generator |
| `.github/workflows/pages.yml` | Auto-deploy workflow |

## Next Steps

- Add presets for more complex configurations
- Implement magnet strength/size control
- Add color trails to trace particle paths
- Physics teaching mode with field line equations
- Export field visualization as image
