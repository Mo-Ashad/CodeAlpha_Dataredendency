# API Routes & Documentation

## 🌐 Available Routes

### 1. **GET /** - Dashboard
**URL:** `http://localhost:5000/`

**Description:** Main dashboard showing statistics and form to add records

**Returns:** HTML page with:
- Total records count
- Duplicate records count  
- Clean records count
- Form to add new student record
- Info card about the system

**Flow:**
```
User visits / → Flask renders index.html → JavaScript calls /stats → Stats display
```

---

### 2. **POST /add** - Add Student Record
**URL:** `http://localhost:5000/add`

**Method:** `POST`

**Form Data Required:**
```
name   (string, required)
email  (string, required)
phone  (string, required)
course (string, required)
```

**Process:**
1. Validates all fields are provided
2. Checks if email OR phone already exists
3. If duplicate found → Flash error, redirect to /
4. If unique → Insert into database, Flash success, redirect to /

**Success Response:**
- Flash message: "✓ Record added successfully!"
- Redirects to `/`

**Error Response (Duplicate):**
- Flash message: "⚠️ Duplicate record found! Email or Phone already exists."
- Redirects to `/`

**Error Response (Missing Fields):**
- Flash message: "All fields are required!"
- Redirects to `/`

**Example HTML Form:**
```html
<form action="/add" method="POST">
    <input type="text" name="name" placeholder="Enter full name" required>
    <input type="email" name="email" placeholder="Enter email address" required>
    <input type="text" name="phone" placeholder="Enter phone number" required>
    <input type="text" name="course" placeholder="Enter course name" required>
    <button type="submit">Add Record</button>
</form>
```

---

### 3. **GET /view** - View All Records
**URL:** `http://localhost:5000/view`

**Method:** `GET`

**Description:** Display all student records in a table

**Returns:** HTML page with:
- Table of all students
- Columns: ID, Name, Email, Phone, Course, Added Date
- Records sorted by newest first
- Back button to dashboard

**Table Structure:**
```
ID | Name | Email | Phone | Course | Added On
---|------|-------|-------|--------|----------
1  | John | j@... | 123.. | CS101  | 2024-06-20
2  | Jane | j@... | 456.. | CS102  | 2024-06-19
...
```

---

### 4. **GET /duplicates** - Find Duplicate Records
**URL:** `http://localhost:5000/duplicates`

**Method:** `GET`

**Description:** Find and display all records with duplicate email or phone

**Returns:** HTML page with:
- Count of duplicate records found
- Table of duplicate records
- Highlighted email/phone fields (marked as duplicates)
- "Remove All Duplicates" button if duplicates found
- Success message if no duplicates found

**Duplicate Detection Logic:**
```
A record is a DUPLICATE if:
- Its email matches another record's email
  OR
- Its phone matches another record's phone
```

**Examples:**
```
Record 1: john@example.com, 123-456  ✓ (first occurrence)
Record 2: john@example.com, 789-123  ✗ DUPLICATE (same email)
Record 3: jane@example.com, 123-456  ✗ DUPLICATE (same phone as Record 1)
```

---

### 5. **GET /remove** - Remove Duplicate Records
**URL:** `http://localhost:5000/remove`

**Method:** `GET`

**Description:** Automatically remove duplicates, keeping only the oldest record

**Process:**
1. Find all records with duplicate email/phone
2. For each duplicate group, identify the oldest record (MIN id)
3. Delete all other records in that group
4. Flash success message
5. Redirect to `/`

**Removal Logic:**
```
Before:
ID 1: john@example.com (oldest)  ← KEEP
ID 5: john@example.com (newer)   ← DELETE
ID 9: john@example.com (newest)  ← DELETE

After:
ID 1: john@example.com ✓
```

**Response:**
- Flash message: "✓ Removed X duplicate records!"
- Redirects to `/`

---

### 6. **GET /stats** - Get Statistics (JSON)
**URL:** `http://localhost:5000/stats`

**Method:** `GET`

**Description:** Return database statistics as JSON

**Returns:**
```json
{
    "total_records": 120,
    "duplicate_records": 18,
    "clean_records": 102
}
```

**Calculations:**
```
total_records = Count of all records in database
duplicate_records = Count of records with duplicate email or phone
clean_records = total_records - duplicate_records
```

**Usage:** Dashboard calls this endpoint every 5 seconds to update stats

**Example JavaScript:**
```javascript
fetch('/stats')
    .then(response => response.json())
    .then(data => {
        console.log(data.total_records);      // 120
        console.log(data.duplicate_records);  // 18
        console.log(data.clean_records);      // 102
    });
```

---

## 📊 Complete Request/Response Examples

### Example 1: Add Valid Record
**Request:**
```
POST /add
name=John Doe&email=john@example.com&phone=9876543210&course=CS101
```

**Response:**
```
HTTP 302 Redirect to /
Flash: "✓ Record added successfully!"
```

### Example 2: Add Duplicate Record
**Request:**
```
POST /add
name=John Doe&email=john@example.com&phone=9876543210&course=CS101
```

(Email already exists from Example 1)

**Response:**
```
HTTP 302 Redirect to /
Flash: "⚠️ Duplicate record found! Email or Phone already exists."
```

### Example 3: Get Statistics
**Request:**
```
GET /stats
```

**Response:**
```json
HTTP 200 OK
{
    "total_records": 1,
    "duplicate_records": 0,
    "clean_records": 1
}
```

---

## 🔐 Security Features

### SQL Injection Prevention
All queries use parameterized queries:
```python
# ✅ SAFE - Using ?
cursor.execute('SELECT * FROM students WHERE email = ?', (email,))

# ❌ UNSAFE - String concatenation
cursor.execute(f'SELECT * FROM students WHERE email = {email}')
```

### Error Handling
```python
try:
    # Database operation
except Exception as e:
    flash(f'Error: {str(e)}', 'error')
    return redirect(url_for('index'))
```

### Input Validation
```python
if not all([name, email, phone, course]):
    flash('All fields are required!', 'error')
```

---

## 📈 Database Schema

### Table: students
```sql
Column      | Type                    | Notes
------------|-------------------------|------------------
id          | INTEGER PRIMARY KEY     | Auto-incrementing
name        | TEXT NOT NULL          | Student full name
email       | TEXT NOT NULL          | Student email
phone       | TEXT NOT NULL          | Student phone number
course      | TEXT NOT NULL          | Course name
created_at  | TIMESTAMP               | Auto-set to current time
```

---

## 🧪 Testing Scenarios

### Scenario 1: Normal Workflow
```
1. GET / → See empty dashboard
2. POST /add → Add "John, john@ex.com, 9876, CS"
3. GET /stats → Returns {total: 1, duplicates: 0, clean: 1}
4. GET /view → Shows 1 record
5. GET /duplicates → Shows "No duplicates found"
```

### Scenario 2: Duplicate Detection
```
1. POST /add → Add "John, john@ex.com, 9876, CS"
2. POST /add → Try "Jane, john@ex.com, 1234, CS"
   → Error: Duplicate email
3. POST /add → Try "Jane, jane@ex.com, 9876, CS"
   → Error: Duplicate phone
```

### Scenario 3: Removing Duplicates
```
1. POST /add → Add "John, john@ex.com, 9876, CS"    (ID: 1)
2. POST /add → Add "John2, john@ex.com, 1234, CS"   (ID: 2)
   → If we remove phone check... (for testing)
3. GET /remove → Removes ID 2, keeps ID 1
4. GET /view → Shows only "John" record
```

---

## 💡 Common Issues & Solutions

### Issue: Form submits but nothing happens
**Solution:** Check browser console for JavaScript errors. Make sure /stats endpoint is working.

### Issue: Duplicate records still appear after removal
**Solution:** Refresh the page. Check that both email AND phone match.

### Issue: Stats not updating
**Solution:** Check that /stats endpoint returns valid JSON. Open browser DevTools and check network tab.

### Issue: Flash message doesn't appear
**Solution:** Make sure base.html has flash message HTML. Check that form redirects after POST.

---

## 🚀 Performance Tips

1. **Stats Caching** - Update interval set to 5 seconds (can be increased)
2. **Database Indexing** - Add indexes for frequently searched columns:
   ```sql
   CREATE INDEX idx_email ON students(email);
   CREATE INDEX idx_phone ON students(phone);
   ```
3. **Pagination** - For large datasets, implement pagination in /view route

---

## 📝 Development Notes

- All timestamps are stored in ISO format
- Database auto-creates on first app run
- No authentication required (can be added for production)
- Debug mode enabled by default (change for production)
- All errors are caught and displayed to user

---

Last Updated: 2024
