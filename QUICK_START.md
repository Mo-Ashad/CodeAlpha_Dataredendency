# ⚡ Quick Start Guide

Get your Data Redundancy Removal System running in 2 minutes!

## 📥 Step 1: Add Files to Your Project

Copy these files to your project folder:

```
app.py              → Project root
requirements.txt    → Project root
base.html          → templates/ folder
index.html         → templates/ folder (replace old one)
view.html          → templates/ folder
duplicates.html    → templates/ folder
```

Your folder should look like:
```
DATA_REDUNDANCY/
├── app.py                    ✅ NEW
├── requirements.txt          ✅ NEW
├── students.db              (auto-created)
├── templates/
│   ├── index.html           ✅ UPDATED
│   ├── base.html            ✅ NEW
│   ├── view.html            ✅ NEW
│   └── duplicates.html      ✅ NEW
└── static/
    └── style.css            (no changes)
```

## 📦 Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

## 🚀 Step 3: Run the App

```bash
python app.py
```

You should see:
```
 * Running on http://127.0.0.1:5000
 * Press CTRL+C to quit
```

## 🌐 Step 4: Open in Browser

Visit: **http://localhost:5000**

## ✅ You're Done!

Your app is running! Try:
- ✓ Add a student record
- ✓ Add another with same email (see error)
- ✓ Go to "Duplicates" to see duplicate detection
- ✓ Click "Records" to view all data
- ✓ Watch stats update automatically

---

## 🎯 What Each Page Does

| Page | URL | Purpose |
|------|-----|---------|
| Dashboard | / | Add records, see stats |
| Records | /view | View all students |
| Duplicates | /duplicates | See duplicate records |
| Remove | /remove | Delete duplicates |

---

## 🐛 Still Having Issues?

### Error: "No module named flask"
```bash
pip install -r requirements.txt
```

### Error: "Port 5000 already in use"
- Close other Flask apps
- Or change port in app.py: `app.run(debug=True, port=8000)`

### Database not working?
- Delete `students.db` and restart app
- It will auto-create fresh database

---

## 📚 More Information

- **Full Setup Guide:** See `SETUP_GUIDE.md`
- **API Documentation:** See `API_DOCUMENTATION.md`
- **Code Comments:** Check `app.py` for detailed comments

---

Enjoy! 🎉
