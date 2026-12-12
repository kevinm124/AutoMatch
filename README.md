# AutoMatch SI 🚗

AutoMatch SI is a modern, mobile-friendly car discovery tool specifically tailored for the Slovenian automotive market. It streamlines the car-buying journey by matching users with vehicles based on lifestyle, budget, and ownership costs through an intuitive, interactive interface.

The frontend (`index.html`) works on its own with built-in demo data. Run `Server.py` to get **live listings from Avto.net**: it scrapes in the background while you go through the quiz and streams progress to the page.

![Vibe Selection](Assets/LandingPage.png)

![Budget and Filters](Assets/Filter.png)


## 🛠 How It Works

AutoMatch SI guides users through a progressive, four-step flow to find their perfect match:

Vibe: Select a car category that fits your current lifestyle (e.g., City, Family, Adventure).

Filters: Apply realistic constraints including manufacturing year and previous ownership.

Budget: Define clear affordability limits.

Results: Swipe through a curated stack of matched cars, view details, and save your favorites.

All matching logic, scoring and UI state are handled client-side; the server only provides data.

## How to run it

**Requirements:** Python 3.11+

```powershell
# Create and activate a virtual environment
python -m venv venv
.\venv\Scripts\activate        # macOS/Linux: source venv/bin/activate

# Install the requirements
pip install -r requirements.txt

# Start the server (scrapes Avto.net in the background)
python Server.py
```

Then open <http://localhost:5000>. Results are cached in `cars.json` for 6 hours.

**Demo mode (no Python):** open `index.html` directly, or serve the folder with `python -m http.server` / VS Code's **Live Server**: the app uses its built-in sample cars.

### Optional settings

| Variable | Default | Description |
|---|---|---|
| `AUTOMATCH_HOST` | `127.0.0.1` | Bind address (`0.0.0.0` to open it to your LAN, e.g. for testing on your phone) |
| `AUTOMATCH_PORT` | `5000` | Port |
| `AUTOMATCH_DEBUG` | off | Set to `1` to save raw listing HTML (`debug_*.html`) and inspect it at `/api/debug` |

### Tests

```powershell
pip install -r requirements-dev.txt
python -m pytest
```

---

## Features

| Feature | Description |
|---|---|
| 🎯 Progressive quiz | Vibe → Filters → Budget → Results |
| 🃏 Swipe cards | Draggable cards (mouse, touch, or ← → keys) |
| 💶 Maintenance Math | Estimated annual insurance + registration + service |
| 🇸🇮 Slovensko poreklo | Badge for Slovenian-origin cars |
| ❤️ Liked cars library | Save cars, compare yearly costs |
| 🔗 Share link | Encode your preferences in a URL |
| ⚙️ Transmission filter | Automatic / manual / any |

---

## File Structure

```
AutoMatch/
├── index.html            # Frontend (logic, styles and HTML in one file)
├── Server.py             # Flask server + Avto.net scraper
├── requirements.txt      # Runtime dependencies
├── requirements-dev.txt  # + pytest
├── tests/                # Parser and route tests
└── Assets/               # Screenshots for this README
```

---

## Extending

- Add more car categories by editing `CATEGORIES` in `Server.py`
- Add more model specs (length, trunk) to `MODEL_SPECS` in `Server.py`
- Adjust scoring weights in the `scoreCar()` function in `index.html`
- Add more demo cars to `FALLBACK_CARS` in `index.html`

## Roadmap

- Going live as an official website
- More cars in every category

## License
This project is licensed under the MIT License - see the LICENSE file for details
