# PoE2 Inspector

A real-time overlay application for Path of Exile 2 that displays detailed item information and provides instant trade search capabilities.

![.NET 8.0](https://img.shields.io/badge/.NET-8.0-512BD4?logo=dotnet)
![Python 3.13](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)
![WPF](https://img.shields.io/badge/WPF-Windows-0078D4?logo=windows)
![License](https://img.shields.io/badge/license-MIT-green)

## 🎮 Features

### Item Inspection
- **Hotkey-activated overlay** - Press `Ctrl+C` while hovering over items in-game
- **Real-time item parsing** - Instantly displays item information from clipboard
- **Color-coded mods** - Visual indicators for special mod types:
  - ⚪ Enchantments (white)
  - 🔵 Runes (dark blue)
  - 🟢 Desecrated mods (forest green)
  - 🔴 Corrupted items (red)
- **Metadata display** - Shows prefix/suffix information for each modifier
- **Smart positioning** - Overlay automatically positions near cursor without obscuring game view

### Trade Integration
- **One-click trade search** - Opens PoE2 Trade with pre-configured filters
- **Mod-filtered searches** - Automatically filters by item modifiers for precise results
- **Stat ID mapping** - Maps 14+ common stats to official PoE2 Trade API stat IDs:
  - Life, Mana, Energy Shield
  - Elemental Resistances (Cold, Fire, Lightning)
  - Damage types (Spell, Physical, Elemental)
  - Attack/Cast Speed
  - Critical Hit Chance
- **Smart filtering** - Reduces search results by up to 83% compared to base type searches

### Technical Highlights
- **C# .NET 8.0 WPF** - Modern Windows desktop application
- **Python 3.13 backend** - Trade API integration with cloudscraper
- **Global hotkey system** - Non-intrusive game overlay
- **Clipboard monitoring** - Seamless item data capture
- **PoE2 Trade API integration** - Official trade search with stat filters

## 📋 Prerequisites

- Windows 10/11
- .NET 8.0 Runtime
- Python 3.13+
- Path of Exile 2 (game must be running)

## 🚀 Installation

### 1. Clone the repository
```bash
git clone https://github.com/elojorge/POE_item_pricing.git
cd POE_item_pricing
```

### 2. Install Python dependencies
```bash
cd Services/Trade/python_api
pip install -r requirements.txt
```

### 3. Build the application
```bash
dotnet build PoE2Inspector.sln
```

### 4. Run the application
```bash
# Using the batch file
Executar.bat

# Or directly
dotnet run
```

## 🎯 Usage

1. **Launch PoE2 Inspector** - Run `Executar.bat` or the built executable
2. **Start Path of Exile 2** - The overlay will detect the game window
3. **Hover over an item** in-game
4. **Press `Ctrl+C`** - The overlay appears with detailed item information
5. **Click "Trade" button** - Opens PoE2 Trade with filters matching the item's mods
6. **Press `Ctrl+D`** or click `❌` to close the overlay

### Keyboard Shortcuts
- `Ctrl+C` - Show item overlay (while hovering over item)
- `Ctrl+D` - Hide overlay
- `ESC` - Close application

## 🔧 Configuration

### Python API Settings
Edit `Services/Trade/python_api/config.py`:
```python
API_BASE_URL = "https://www.pathofexile.com"
LEAGUE = "Standard 2"  # Change to your current league
```

### Adding New Stat Mappings
Edit `Services/Trade/python_api/trade_client.py`:
```python
stat_mappings = {
    "your mod text": "explicit.stat_XXXXXXXX",
    # Add more mappings here
}
```

Use the `/api/trade2/data/stats` endpoint to find stat IDs.

## 📁 Project Structure

```
PoE2Inspector/
├── Domain/              # Data models (Item, ModLine, StatLine)
├── Services/
│   ├── Clipboard/       # Windows clipboard integration
│   ├── GameWindow/      # Game window detection
│   ├── Hotkey/          # Global hotkey registration
│   ├── Overlay/         # Overlay window management
│   ├── Parser/          # Item text parsing engine
│   └── Trade/           # PoE2 Trade API integration
│       └── python_api/  # Python backend for trade searches
├── UI/                  # WPF user interface (OverlayWindow)
├── App.xaml            # Application entry point
└── AppHost.cs          # Dependency injection setup
```

## 🛠️ Technical Details

### Item Parsing
The parser (`Services/Parser/ItemParser.cs`) extracts:
- Item rarity, name, and base type
- Item level and requirements
- Properties (damage, armor, etc.)
- Implicit, explicit, enchant, and corrupted modifiers
- Prefix/suffix metadata

### Trade Search Process
1. **C# application** sends item data to Python wrapper
2. **Python client** maps mod text to stat IDs using regex patterns
3. **API request** posts to `/api/trade2/search/poe2/{league}` with filters
4. **Response** returns search ID
5. **Browser** opens results page with search ID

### Stat ID Mapping
The system uses two types of stat IDs:
- **Pseudo stats** (`pseudo.pseudo_X`) - Aggregate totals (preferred for Life, Mana, ES, Resistances)
- **Explicit stats** (`explicit.stat_X`) - Specific mod sources (used for damage, speed, crit)

## 🐛 Troubleshooting

### Overlay not appearing
- Ensure Path of Exile 2 is running
- Check that the game window is detected (logs will show)
- Verify hotkey isn't conflicting with game bindings

### Trade search not filtering mods
- Check logs in `Services/Trade/python_api/` for stat mapping errors
- Verify Python dependencies are installed
- Ensure `.env` file exists with correct API settings

### Python errors
```bash
# Reinstall dependencies
pip install --force-reinstall -r requirements.txt
```

## 📊 Performance

- **Parse time**: <50ms for typical items
- **Trade search**: 1-2 seconds (includes API rate limiting)
- **Memory usage**: ~50-80MB
- **CPU usage**: <1% idle, <5% during parsing

## 🤝 Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Development Setup
```bash
# Enable hot reload for WPF
dotnet watch run

# Run Python tests
cd Services/Trade/python_api
python -m pytest
```

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- [Path of Exile 2](https://www.pathofexile.com/) by Grinding Gear Games
- [cloudscraper](https://github.com/venomous/cloudscraper) - Cloudflare bypass for Python
- PoE2 Trade API - Official trade search functionality

## ⚠️ Disclaimer

This is a third-party tool and is not affiliated with or endorsed by Grinding Gear Games. Use at your own risk. The tool does not modify game files or memory - it only reads clipboard data and interacts with the official PoE2 Trade website.

---

**Made with ❤️ for the PoE2 community**
