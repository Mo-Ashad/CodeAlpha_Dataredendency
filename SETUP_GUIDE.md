# Data Redundancy Removal System - Flask Backend Setup Guide

## 📁 Project Structure

After adding the backend, your project should look like this:

```
DATA_REDUNDANCY/
│
├── app.py                          # ✅ NEW - Main Flask application
├── requirements.txt                # ✅ NEW - Python dependencies
├── students.db                     # Auto-created on first run
│
├── templates/
│   ├── index.html                  # Modified (add dynamic stats)
│   ├── base.html                   # ✅ NEW - Base template
│   ├── view.html                   # ✅ NEW - View all records
│   └── duplicates.html             # ✅ NEW - Show duplicates
│
└── static/
    └── style.css                   # Keep as is (no changes)
```

---

## 🚀 Installation Steps

### 1. **Install Python Dependencies**

Open terminal/command prompt in your project folder and run:

```bash
pip install -r requirements.txt
```

This will install:
- Flask (web framework)
- Werkzeug (Flask utilities)

### 2. **Replace Templates Folder**

Replace the old `templates/index.html` with the new one that includes:
- Dynamic stats that fetch from `/stats` endpoint
- Flash messages for success/error feedback
- Template inheritance with base.html

Copy these new template files to `templates/` folder:
- `base.html` - Shared layout with sidebar and topbar
- `view.html` - Display all records page
- `duplicates.html` - Display duplicate records page

### 3. **Replace app.py**

Copy the new `app.py` to your project root folder.

---

## 🏃 Running the Application

From your project folder, run:

```bash
python app.py
```

You should see output like:
```
 * Running on http://127.0.0.1:5000
 * Press CTRL+C to quit
```

### 4. **Open in Browser**

Navigate to: **http://localhost:5000**

---

## 📝 Features Implemented

### ✅ **GET / - Dashboard**
- Shows statistics (total, duplicates, clean records)
- Form to add new student records
- Stats auto-update every 5 seconds
- Flash messages for feedback

### ✅ **POST /add - Add Record**
- Validates all fields are filled
- Checks for duplicates (email OR phone)
- Shows error if duplicate found
- Shows success message if added
- Prevents SQL injection with parameterized queries

### ✅ **GET /view - View All Records**
- Displays all student records in table format
- Shows ID, Name, Email, Phone, Course, Date Added
- Sorted by newest first

### ✅ **GET /duplicates - Find Duplicates**
- Shows all records with duplicate email/phone
- Highlights duplicate fields
- Provides "Remove All Duplicates" button
- Shows message if database is clean

### ✅ **GET /remove - Remove Duplicates**
- Automatically removes duplicate records
- Keeps the oldest record of each group
- Uses safe transaction handling
- Shows confirmation message

### ✅ **GET /stats - Statistics (JSON)**
- Returns statistics as JSON
- Used by dashboard to update stats cards
- Returns: total_records, duplicate_records, clean_records

---

## 🛡️ Security Features

✓ **SQL Injection Prevention** - Uses parameterized queries
✓ **Error Handling** - Try-except blocks catch errors gracefully
✓ **Input Validation** - Checks for empty/invalid fields
✓ **Duplicate Detection** - Prevents duplicate data entry
✓ **Flash Messages** - Safe message display to users

---

## 📊 Database Schema

The `students.db` file is automatically created with this table:

```sql
CREATE TABLE students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL,
    phone TEXT NOT NULL,
    course TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
```

---

## 🐛 Troubleshooting

### Issue: "Module not found" error
**Solution:** Install requirements:
```bash
pip install -r requirements.txt
```

### Issue: "Address already in use" error
**Solution:** Flask is already running. Stop it (Ctrl+C) and restart.

### Issue: Database locked error
**Solution:** Close any other processes using the database and restart the app.

### Issue: Static files not loading
**Solution:** Make sure `static/style.css` is in the correct folder with the proper filename.

---

## 📱 How the App Works

### Adding a Record:
1. User fills form: Name, Email, Phone, Course
2. User clicks "Add Record"
3. Server checks if Email OR Phone already exists
4. If duplicate → Show error message
5. If unique → Save to database, show success
6. Stats cards auto-update

### Removing Duplicates:
1. Go to "Duplicates" page
2. See all records with duplicate email/phone
3. Click "Remove All Duplicates"
4. System keeps oldest record, deletes newer ones
5. Returns to dashboard with confirmation

### Viewing Records:
1. Click "Records" in sidebar
2. See table of all student records
3. Records sorted by newest first

---

## 🔧 Customization

### Change Secret Key (Important for Production)
Open `app.py` and change this line:
```python
app.secret_key = 'your-secret-key-here'
```

To something like:
```python
app.secret_key = 'my-super-secret-key-12345'
```

### Change Port Number
In `app.py`, change the last line:
```python
app.run(debug=True, port=8000)  # Changes port to 8000
```

### Enable/Disable Debug Mode
In `app.py`, change:
```python
app.run(debug=False)  # Disables debug mode
```

---

## 📚 File Descriptions

| File | Purpose |
|------|---------|
| `app.py` | Main Flask application with all routes and logic |
| `requirements.txt` | Python package dependencies |
| `base.html` | Base template with sidebar, topbar, and flash messages |
| `index.html` | Dashboard with form and dynamic stats |
| `view.html` | Page showing all records in table format |
| `duplicates.html` | Page showing duplicate records |
| `style.css` | CSS styling (unchanged from original) |
| `students.db` | SQLite database (auto-created) |

---

## ✨ Next Steps

1. Test adding records
2. Check the "Duplicates" page
3. Use "Remove Duplicates" to clean data
4. Monitor stats on dashboard
5. Try adding duplicate records to see error handling

---

## 📞 Support Notes

- All routes use POST/GET correctly
- Database auto-creates on first run
- Flash messages appear at top of page and disappear after 5 seconds
- Stats update every 5 seconds automatically
- All database queries are parameterized for security

Enjoy your Data Redundancy Removal System! 🎉
