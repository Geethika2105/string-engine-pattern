# QUICK REFERENCE CARD

## 🚀 TO START THE APPLICATION

```bash
python main.py
```

---

## 📋 FIRST TIME SETUP

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Verify installation
python -c "import matplotlib; print('Ready!')"

# 3. Run the app
python main.py
```

---

## 🎮 BASIC USAGE

1. **Enter Text**: Paste text or click "Load File"
2. **Enter Pattern**: Type what you want to find
3. **Select Algorithm**: Choose from dropdown
4. **Click Search**: See instant results
5. **View Results**: Matches appear with context
6. **Export**: Save results to file

---

## 🔧 ALGORITHMS (What to choose)

| Situation | Use |
|-----------|-----|
| Learning/Teaching | **Naive** |
| General Purpose | **Boyer-Moore** |
| Multiple patterns | **Rabin-Karp** |
| Guaranteed speed | **KMP** |

---

## 📊 COMPARE ALL ALGORITHMS

Click "Compare All" button to:
- Run all 4 algorithms
- See performance chart
- Find fastest method
- View timing comparison

---

## 💾 EXPORT RESULTS

1. After search, go to **File → Export Results**
2. Choose location and filename
3. Results saved as .txt file

---

## 🎨 THEME TOGGLE

**View → Toggle Dark Mode** to switch between light/dark themes

---

## 📖 GET HELP

- **Help → About**: Project information
- **Help → Algorithm Info**: Algorithm details
- Read **README.md** for full documentation
- Check **SETUP.md** for installation help

---

## 🐛 TROUBLESHOOTING

### App won't start
```bash
pip install --upgrade matplotlib
python main.py
```

### No module error
```bash
pip install -r requirements.txt
```

### GUI looks wrong
- Restart application
- Check system theme is enabled
- Try light mode

---

## 📁 IMPORTANT FILES

| File | Purpose |
|------|---------|
| `main.py` | Start here |
| `gui.py` | Complete interface |
| `README.md` | Full documentation |
| `SETUP.md` | Installation help |
| `algorithms/` | Algorithm implementations |
| `utils/` | Helper utilities |

---

## ⚡ KEYBOARD SHORTCUTS

| Action | Shortcut |
|--------|----------|
| Search | Press Enter in pattern field |
| Clear all | "Clear All" button |
| Toggle dark mode | Menu → View |
| Load file | "Load File" button |
| Export results | Menu → File → Export |

---

## 📝 MENU REFERENCE

### File Menu
- Open Text File
- Export Results
- Exit

### View Menu
- Toggle Dark Mode
- Clear History

### Help Menu
- About
- Algorithm Info

---

## 💡 TIPS & TRICKS

✓ Test with small patterns first
✓ Use case-insensitive for varied text
✓ Compare algorithms with same input
✓ Export results for reports
✓ Press Enter to quick search
✓ Use "Load File" for large texts
✓ Watch the performance chart

---

## 🎯 COMMON TASKS

**Search in file:**
1. Click Load File
2. Enter pattern
3. Click Search

**Compare algorithms:**
1. Enter text and pattern
2. Click "Compare All"
3. View chart

**Save results:**
1. Perform search
2. File → Export Results
3. Choose location

**Search case-insensitive:**
1. Check "Case Insensitive"
2. Perform search

---

## 🚀 PERFORMANCE NOTES

- **Naive**: Slower, educational (O(n×m))
- **KMP**: Consistent (O(n+m))
- **Rabin-Karp**: Very fast average (O(n+m) avg)
- **Boyer-Moore**: Usually fastest (O(n/m))

---

## 📊 OUTPUT INTERPRETATION

- **Matches Found**: Number of pattern occurrences
- **Time**: How long search took (seconds)
- **Algorithm**: Method used
- **Positions**: Where matches are in text

---

## ✅ PRE-SUBMISSION CHECKLIST

- [ ] App runs without errors
- [ ] All algorithms work
- [ ] GUI displays correctly
- [ ] Charts appear
- [ ] Export works
- [ ] Documentation present
- [ ] No missing files

---

## 🔗 FILE STRUCTURE

```
stringpatternengine/
├── main.py             ← Start here
├── gui.py              ← Interface
├── algorithms/         ← 4 algorithms
├── utils/              ← Helper code
├── README.md           ← Full docs
├── SETUP.md            ← Setup help
└── requirements.txt    ← Dependencies
```

---

## 🎓 FOR ACADEMIC SUBMISSION

Include these in your submission:
✓ All Python files
✓ README.md
✓ SETUP.md
✓ requirements.txt
✓ This quick reference
✓ Sample search results
✓ Performance comparison charts

---

## 🔄 WORKFLOW

```
Install Dependencies
       ↓
Run Application (python main.py)
       ↓
Load Text / Enter Pattern
       ↓
Choose Algorithm
       ↓
Click Search
       ↓
View Results & Performance
       ↓
(Optional) Compare All Algorithms
       ↓
(Optional) Export Results
```

---

## 💾 COMMON COMMANDS

```bash
# Full setup
pip install -r requirements.txt && python main.py

# Just run
python main.py

# Test import
python -c "from algorithms import ALGORITHMS; print(list(ALGORITHMS.keys()))"

# Check matplotlib
python -c "import matplotlib; print(matplotlib.__version__)"
```

---

**Version**: 1.0  
**Status**: Complete & Ready  
**Last Updated**: 2024

---

**Questions?**  
→ Read README.md  
→ Check SETUP.md  
→ Review code comments  

**Ready to go!** 🚀
