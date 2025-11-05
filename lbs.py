from flask import Flask, render_template, request, jsonify
import json
import os

app = Flask(__name__)

# Initialize data structures
books = {}
book_status = {}

# Load data from file if exists
def load_data():
    global books, book_status
    try:
        if os.path.exists('library_data.json'):
            with open('library_data.json', 'r') as f:
                data = json.load(f)
                books = data.get('books', {})
                book_status = data.get('book_status', {})
    except Exception as e:
        print(f"Error loading data: {e}")

# Save data to file
def save_data():
    try:
        data = {
            'books': books,
            'book_status': book_status
        }
        with open('library_data.json', 'w') as f:
            json.dump(data, f)
    except Exception as e:
        print(f"Error saving data: {e}")

# Load data on startup
load_data()

# Backend functions adapted for web
def add_book(book_id, title):
    try:
        book_id = int(book_id)
    except ValueError:
        return {"success": False, "message": "Invalid ID. Please enter a number."}

    if book_id in books:
        return {"success": False, "message": "Book ID already exists."}

    if not title.strip():
        return {"success": False, "message": "Title cannot be empty."}

    books[book_id] = title.strip()
    book_status[book_id] = True
    save_data()
    return {"success": True, "message": f"Book added successfully: ID={book_id}, Title='{title}'"}

def view_books():
    if not books:
        return {"success": True, "message": "No books in the library yet.", "books": []}
    
    book_list = []
    for book_id, title in books.items():
        status = "Available" if book_status.get(book_id, True) else "Issued"
        book_list.append({
            "id": book_id,
            "title": title,
            "status": status
        })
    
    return {"success": True, "books": book_list}

def issue_book(book_id):
    try:
        book_id = int(book_id)
    except ValueError:
        return {"success": False, "message": "Invalid ID. Please enter a number."}

    if book_id not in books:
        return {"success": False, "message": "Book ID not found."}

    if book_status.get(book_id, True):
        book_status[book_id] = False
        save_data()
        return {"success": True, "message": f"Book issued successfully: {books[book_id]}"}
    else:
        return {"success": False, "message": "Book is already issued."}

def return_book(book_id):
    try:
        book_id = int(book_id)
    except ValueError:
        return {"success": False, "message": "Invalid ID. Please enter a number."}

    if book_id not in books:
        return {"success": False, "message": "Book ID not found."}

    if not book_status.get(book_id, True):
        book_status[book_id] = True
        save_data()
        return {"success": True, "message": f"Book returned successfully: {books[book_id]}"}
    else:
        return {"success": False, "message": "That book was not issued."}

def generate_report():
    total = len(books)
    issued = sum(1 for s in book_status.values() if not s)
    available = total - issued
    return {
        "success": True,
        "total": total,
        "issued": issued,
        "available": available
    }

# Routes
@app.route('/')
def index():
    # Serve the HTML page
    return '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Python Library Management System</title>
    <style>
        :root {
            --primary: #4361ee;
            --secondary: #3f37c9;
            --success: #4cc9f0;
            --info: #4895ef;
            --warning: #f72585;
            --light: #f8f9fa;
            --dark: #212529;
            --gray: #6c757d;
        }
        
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        }
        
        body {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: var(--dark);
            min-height: 100vh;
            padding: 20px;
        }
        
        .container {
            max-width: 1200px;
            margin: 0 auto;
        }
        
        header {
            text-align: center;
            margin-bottom: 30px;
            color: white;
        }
        
        h1 {
            font-size: 2.5rem;
            margin-bottom: 10px;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        }
        
        .subtitle {
            font-size: 1.2rem;
            opacity: 0.9;
        }
        
        .card {
            background: white;
            border-radius: 15px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            overflow: hidden;
            margin-bottom: 30px;
        }
        
        .card-header {
            background: var(--primary);
            color: white;
            padding: 15px 20px;
            font-size: 1.3rem;
            font-weight: 600;
        }
        
        .card-body {
            padding: 20px;
        }
        
        .dashboard {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }
        
        .stat-card {
            background: white;
            border-radius: 10px;
            padding: 20px;
            text-align: center;
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
            transition: transform 0.3s;
        }
        
        .stat-card:hover {
            transform: translateY(-5px);
        }
        
        .stat-number {
            font-size: 2.5rem;
            font-weight: 700;
            color: var(--primary);
            margin: 10px 0;
        }
        
        .stat-label {
            color: var(--gray);
            font-size: 1rem;
        }
        
        .controls {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 15px;
            margin-bottom: 30px;
        }
        
        .btn {
            padding: 12px 20px;
            border: none;
            border-radius: 8px;
            font-size: 1rem;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s;
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 8px;
        }
        
        .btn-primary {
            background: var(--primary);
            color: white;
        }
        
        .btn-primary:hover {
            background: var(--secondary);
        }
        
        .btn-success {
            background: var(--success);
            color: white;
        }
        
        .btn-warning {
            background: var(--warning);
            color: white;
        }
        
        .btn-info {
            background: var(--info);
            color: white;
        }
        
        .btn-light {
            background: var(--light);
            color: var(--dark);
        }
        
        .btn:hover {
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(0,0,0,0.2);
        }
        
        .modal {
            display: none;
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: rgba(0,0,0,0.5);
            z-index: 1000;
            align-items: center;
            justify-content: center;
        }
        
        .modal-content {
            background: white;
            border-radius: 15px;
            width: 90%;
            max-width: 500px;
            padding: 0;
            box-shadow: 0 15px 30px rgba(0,0,0,0.3);
            animation: modalAppear 0.3s;
        }
        
        @keyframes modalAppear {
            from { opacity: 0; transform: translateY(-50px); }
            to { opacity: 1; transform: translateY(0); }
        }
        
        .modal-header {
            background: var(--primary);
            color: white;
            padding: 15px 20px;
            border-radius: 15px 15px 0 0;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        
        .modal-title {
            font-size: 1.3rem;
            font-weight: 600;
        }
        
        .close {
            background: none;
            border: none;
            color: white;
            font-size: 1.5rem;
            cursor: pointer;
        }
        
        .modal-body {
            padding: 20px;
        }
        
        .form-group {
            margin-bottom: 20px;
        }
        
        label {
            display: block;
            margin-bottom: 8px;
            font-weight: 600;
        }
        
        input, select {
            width: 100%;
            padding: 12px;
            border: 1px solid #ddd;
            border-radius: 8px;
            font-size: 1rem;
        }
        
        input:focus, select:focus {
            outline: none;
            border-color: var(--primary);
            box-shadow: 0 0 0 2px rgba(67, 97, 238, 0.2);
        }
        
        .modal-footer {
            padding: 15px 20px;
            background: #f8f9fa;
            border-radius: 0 0 15px 15px;
            display: flex;
            justify-content: flex-end;
            gap: 10px;
        }
        
        table {
            width: 100%;
            border-collapse: collapse;
        }
        
        th, td {
            padding: 12px 15px;
            text-align: left;
            border-bottom: 1px solid #eee;
        }
        
        th {
            background: #f8f9fa;
            font-weight: 600;
        }
        
        tr:hover {
            background: #f8f9fa;
        }
        
        .status-available {
            color: #28a745;
            font-weight: 600;
        }
        
        .status-issued {
            color: #dc3545;
            font-weight: 600;
        }
        
        .alert {
            padding: 12px 15px;
            border-radius: 8px;
            margin-bottom: 20px;
        }
        
        .alert-success {
            background: #d4edda;
            color: #155724;
            border: 1px solid #c3e6cb;
        }
        
        .alert-error {
            background: #f8d7da;
            color: #721c24;
            border: 1px solid #f5c6cb;
        }
        
        .report-container {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            margin-top: 20px;
        }
        
        .chart {
            height: 200px;
            display: flex;
            align-items: flex-end;
            justify-content: space-around;
            margin-top: 20px;
        }
        
        .chart-bar {
            width: 60px;
            background: var(--primary);
            border-radius: 5px 5px 0 0;
            position: relative;
        }
        
        .chart-label {
            position: absolute;
            bottom: -25px;
            left: 0;
            width: 100%;
            text-align: center;
            font-size: 0.9rem;
        }
        
        .chart-value {
            position: absolute;
            top: -25px;
            left: 0;
            width: 100%;
            text-align: center;
            font-weight: 600;
        }
        
        @media (max-width: 768px) {
            .dashboard {
                grid-template-columns: 1fr;
            }
            
            .controls {
                grid-template-columns: 1fr;
            }
            
            h1 {
                font-size: 2rem;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>📚 Python Library System</h1>
            <p class="subtitle">Manage your library collection with ease</p>
        </header>
        
        <div class="dashboard">
            <div class="stat-card">
                <div class="stat-label">Total Books</div>
                <div class="stat-number" id="total-books">0</div>
            </div>
            <div class="stat-card">
                <div class="stat-label">Available Books</div>
                <div class="stat-number" id="available-books">0</div>
            </div>
            <div class="stat-card">
                <div class="stat-label">Issued Books</div>
                <div class="stat-number" id="issued-books">0</div>
            </div>
        </div>
        
        <div class="card">
            <div class="card-header">Library Controls</div>
            <div class="card-body">
                <div class="controls">
                    <button class="btn btn-primary" onclick="openModal('addBookModal')">
                        <i>➕</i> Add Book
                    </button>
                    <button class="btn btn-info" onclick="viewBooks()">
                        <i>📖</i> View Books
                    </button>
                    <button class="btn btn-success" onclick="openModal('issueBookModal')">
                        <i>📝</i> Issue Book
                    </button>
                    <button class="btn btn-warning" onclick="openModal('returnBookModal')">
                        <i>↩️</i> Return Book
                    </button>
                    <button class="btn btn-light" onclick="generateReport()">
                        <i>📊</i> Generate Report
                    </button>
                </div>
                
                <div id="message-area"></div>
                
                <div id="books-table" style="display: none;">
                    <table>
                        <thead>
                            <tr>
                                <th>ID</th>
                                <th>Title</th>
                                <th>Status</th>
                            </tr>
                        </thead>
                        <tbody id="books-tbody">
                        </tbody>
                    </table>
                </div>
                
                <div id="report-container" style="display: none;">
                    <div class="report-container">
                        <div class="stat-card">
                            <div class="stat-label">Total Books</div>
                            <div class="stat-number" id="report-total">0</div>
                        </div>
                        <div class="stat-card">
                            <div class="stat-label">Available Books</div>
                            <div class="stat-number" id="report-available">0</div>
                        </div>
                        <div class="stat-card">
                            <div class="stat-label">Issued Books</div>
                            <div class="stat-number" id="report-issued">0</div>
                        </div>
                    </div>
                    
                    <div class="chart" id="report-chart">
                        <!-- Chart will be generated here -->
                    </div>
                </div>
            </div>
        </div>
    </div>
    
    <!-- Add Book Modal -->
    <div class="modal" id="addBookModal">
        <div class="modal-content">
            <div class="modal-header">
                <div class="modal-title">Add New Book</div>
                <button class="close" onclick="closeModal('addBookModal')">&times;</button>
            </div>
            <div class="modal-body">
                <div class="form-group">
                    <label for="bookId">Book ID</label>
                    <input type="number" id="bookId" placeholder="Enter numeric ID">
                </div>
                <div class="form-group">
                    <label for="bookTitle">Book Title</label>
                    <input type="text" id="bookTitle" placeholder="Enter book title">
                </div>
            </div>
            <div class="modal-footer">
                <button class="btn btn-light" onclick="closeModal('addBookModal')">Cancel</button>
                <button class="btn btn-primary" onclick="addBook()">Add Book</button>
            </div>
        </div>
    </div>
    
    <!-- Issue Book Modal -->
    <div class="modal" id="issueBookModal">
        <div class="modal-content">
            <div class="modal-header">
                <div class="modal-title">Issue Book</div>
                <button class="close" onclick="closeModal('issueBookModal')">&times;</button>
            </div>
            <div class="modal-body">
                <div class="form-group">
                    <label for="issueBookId">Book ID</label>
                    <input type="number" id="issueBookId" placeholder="Enter book ID to issue">
                </div>
            </div>
            <div class="modal-footer">
                <button class="btn btn-light" onclick="closeModal('issueBookModal')">Cancel</button>
                <button class="btn btn-success" onclick="issueBook()">Issue Book</button>
            </div>
        </div>
    </div>
    
    <!-- Return Book Modal -->
    <div class="modal" id="returnBookModal">
        <div class="modal-content">
            <div class="modal-header">
                <div class="modal-title">Return Book</div>
                <button class="close" onclick="closeModal('returnBookModal')">&times;</button>
            </div>
            <div class="modal-body">
                <div class="form-group">
                    <label for="returnBookId">Book ID</label>
                    <input type="number" id="returnBookId" placeholder="Enter book ID to return">
                </div>
            </div>
            <div class="modal-footer">
                <button class="btn btn-light" onclick="closeModal('returnBookModal')">Cancel</button>
                <button class="btn btn-warning" onclick="returnBook()">Return Book</button>
            </div>
        </div>
    </div>
    
    <script>
        // Update dashboard stats on page load
        document.addEventListener('DOMContentLoaded', function() {
            updateStats();
        });
        
        // Modal functions
        function openModal(modalId) {
            document.getElementById(modalId).style.display = 'flex';
        }
        
        function closeModal(modalId) {
            document.getElementById(modalId).style.display = 'none';
            clearMessage();
        }
        
        // Clear message area
        function clearMessage() {
            document.getElementById('message-area').innerHTML = '';
        }
        
        // Show message
        function showMessage(message, type) {
            const messageArea = document.getElementById('message-area');
            messageArea.innerHTML = `
                <div class="alert alert-${type}">
                    ${message}
                </div>
            `;
        }
        
        // Update dashboard statistics
        function updateStats() {
            fetch('/api/generate_report')
                .then(response => response.json())
                .then(data => {
                    if (data.success) {
                        document.getElementById('total-books').textContent = data.total;
                        document.getElementById('available-books').textContent = data.available;
                        document.getElementById('issued-books').textContent = data.issued;
                    }
                });
        }
        
        // Add book function
        function addBook() {
            const bookId = document.getElementById('bookId').value;
            const bookTitle = document.getElementById('bookTitle').value;
            
            if (!bookId || !bookTitle) {
                showMessage('Please fill in all fields', 'error');
                return;
            }
            
            fetch('/api/add_book', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    book_id: bookId,
                    title: bookTitle
                })
            })
            .then(response => response.json())
            .then(data => {
                if (data.success) {
                    showMessage(data.message, 'success');
                    closeModal('addBookModal');
                    document.getElementById('bookId').value = '';
                    document.getElementById('bookTitle').value = '';
                    updateStats();
                } else {
                    showMessage(data.message, 'error');
                }
            })
            .catch(error => {
                showMessage('Error: ' + error, 'error');
            });
        }
        
        // View books function
        function viewBooks() {
            document.getElementById('books-table').style.display = 'block';
            document.getElementById('report-container').style.display = 'none';
            
            fetch('/api/view_books')
                .then(response => response.json())
                .then(data => {
                    const tbody = document.getElementById('books-tbody');
                    tbody.innerHTML = '';
                    
                    if (data.books.length === 0) {
                        tbody.innerHTML = '<tr><td colspan="3" style="text-align: center;">No books in the library yet.</td></tr>';
                        return;
                    }
                    
                    data.books.forEach(book => {
                        const row = document.createElement('tr');
                        row.innerHTML = `
                            <td>${book.id}</td>
                            <td>${book.title}</td>
                            <td class="status-${book.status.toLowerCase()}">${book.status}</td>
                        `;
                        tbody.appendChild(row);
                    });
                    
                    showMessage(`Displaying ${data.books.length} books`, 'success');
                })
                .catch(error => {
                    showMessage('Error: ' + error, 'error');
                });
        }
        
        // Issue book function
        function issueBook() {
            const bookId = document.getElementById('issueBookId').value;
            
            if (!bookId) {
                showMessage('Please enter a book ID', 'error');
                return;
            }
            
            fetch('/api/issue_book', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    book_id: bookId
                })
            })
            .then(response => response.json())
            .then(data => {
                if (data.success) {
                    showMessage(data.message, 'success');
                    closeModal('issueBookModal');
                    document.getElementById('issueBookId').value = '';
                    updateStats();
                } else {
                    showMessage(data.message, 'error');
                }
            })
            .catch(error => {
                showMessage('Error: ' + error, 'error');
            });
        }
        
        // Return book function
        function returnBook() {
            const bookId = document.getElementById('returnBookId').value;
            
            if (!bookId) {
                showMessage('Please enter a book ID', 'error');
                return;
            }
            
            fetch('/api/return_book', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    book_id: bookId
                })
            })
            .then(response => response.json())
            .then(data => {
                if (data.success) {
                    showMessage(data.message, 'success');
                    closeModal('returnBookModal');
                    document.getElementById('returnBookId').value = '';
                    updateStats();
                } else {
                    showMessage(data.message, 'error');
                }
            })
            .catch(error => {
                showMessage('Error: ' + error, 'error');
            });
        }
        
        // Generate report function
        function generateReport() {
            document.getElementById('books-table').style.display = 'none';
            document.getElementById('report-container').style.display = 'block';
            
            fetch('/api/generate_report')
                .then(response => response.json())
                .then(data => {
                    if (data.success) {
                        document.getElementById('report-total').textContent = data.total;
                        document.getElementById('report-available').textContent = data.available;
                        document.getElementById('report-issued').textContent = data.issued;
                        
                        // Create chart
                        const chart = document.getElementById('report-chart');
                        chart.innerHTML = '';
                        
                        if (data.total > 0) {
                            const availableHeight = (data.available / data.total) * 150;
                            const issuedHeight = (data.issued / data.total) * 150;
                            
                            const availableBar = document.createElement('div');
                            availableBar.className = 'chart-bar';
                            availableBar.style.height = `${availableHeight}px`;
                            availableBar.style.background = '#4cc9f0';
                            availableBar.innerHTML = `
                                <div class="chart-value">${data.available}</div>
                                <div class="chart-label">Available</div>
                            `;
                            
                            const issuedBar = document.createElement('div');
                            issuedBar.className = 'chart-bar';
                            issuedBar.style.height = `${issuedHeight}px`;
                            issuedBar.style.background = '#f72585';
                            issuedBar.innerHTML = `
                                <div class="chart-value">${data.issued}</div>
                                <div class="chart-label">Issued</div>
                            `;
                            
                            chart.appendChild(availableBar);
                            chart.appendChild(issuedBar);
                        }
                        
                        showMessage('Report generated successfully', 'success');
                    } else {
                        showMessage('Error generating report', 'error');
                    }
                })
                .catch(error => {
                    showMessage('Error: ' + error, 'error');
                });
        }
    </script>
</body>
</html>
    '''

# API Routes
@app.route('/api/add_book', methods=['POST'])
def api_add_book():
    data = request.get_json()
    book_id = data.get('book_id')
    title = data.get('title')
    result = add_book(book_id, title)
    return jsonify(result)

@app.route('/api/view_books', methods=['GET'])
def api_view_books():
    result = view_books()
    return jsonify(result)

@app.route('/api/issue_book', methods=['POST'])
def api_issue_book():
    data = request.get_json()
    book_id = data.get('book_id')
    result = issue_book(book_id)
    return jsonify(result)

@app.route('/api/return_book', methods=['POST'])
def api_return_book():
    data = request.get_json()
    book_id = data.get('book_id')
    result = return_book(book_id)
    return jsonify(result)

@app.route('/api/generate_report', methods=['GET'])
def api_generate_report():
    result = generate_report()
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)