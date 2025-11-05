<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Python Library Management System</title>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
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
            --bg-gradient: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            --card-shadow: 0 10px 30px rgba(0,0,0,0.2);
            --hover-transform: translateY(-5px);
        }
        
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        }
        
        body {
            background: var(--bg-gradient);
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
            box-shadow: var(--card-shadow);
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
            transform: var(--hover-transform);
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
            transform: var(--hover-transform);
            box-shadow: 0 5px 15px rgba(0,0,0,0.2);
        }
        
        .btn-success {
            background: var(--success);
            color: white;
        }
        
        .btn-success:hover {
            background: #3aa8d0;
            transform: var(--hover-transform);
            box-shadow: 0 5px 15px rgba(0,0,0,0.2);
        }
        
        .btn-warning {
            background: var(--warning);
            color: white;
        }
        
        .btn-warning:hover {
            background: #d41c6d;
            transform: var(--hover-transform);
            box-shadow: 0 5px 15px rgba(0,0,0,0.2);
        }
        
        .btn-info {
            background: var(--info);
            color: white;
        }
        
        .btn-info:hover {
            background: #3a7fd8;
            transform: var(--hover-transform);
            box-shadow: 0 5px 15px rgba(0,0,0,0.2);
        }
        
        .btn-light {
            background: var(--light);
            color: var(--dark);
        }
        
        .btn-light:hover {
            background: #e2e6ea;
            transform: var(--hover-transform);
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
        
        .empty-state {
            text-align: center;
            padding: 40px 20px;
            color: var(--gray);
        }
        
        .empty-state i {
            font-size: 3rem;
            margin-bottom: 15px;
            opacity: 0.5;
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
            <h1><i class="fas fa-book"></i> Python Library System</h1>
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
                        <i class="fas fa-plus"></i> Add Book
                    </button>
                    <button class="btn btn-info" onclick="viewBooks()">
                        <i class="fas fa-book-open"></i> View Books
                    </button>
                    <button class="btn btn-success" onclick="openModal('issueBookModal')">
                        <i class="fas fa-hand-holding"></i> Issue Book
                    </button>
                    <button class="btn btn-warning" onclick="openModal('returnBookModal')">
                        <i class="fas fa-undo"></i> Return Book
                    </button>
                    <button class="btn btn-light" onclick="generateReport()">
                        <i class="fas fa-chart-bar"></i> Generate Report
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
        // Backend simulation using JavaScript and localStorage
        class LibrarySystem {
            constructor() {
                this.books = {};
                this.bookStatus = {};
                this.loadData();
            }
            
            loadData() {
                // Load data from localStorage
                const savedBooks = localStorage.getItem('library_books');
                const savedStatus = localStorage.getItem('library_status');
                
                if (savedBooks) {
                    this.books = JSON.parse(savedBooks);
                }
                
                if (savedStatus) {
                    this.bookStatus = JSON.parse(savedStatus);
                }
            }
            
            saveData() {
                // Save data to localStorage
                localStorage.setItem('library_books', JSON.stringify(this.books));
                localStorage.setItem('library_status', JSON.stringify(this.bookStatus));
            }
            
            addBook(bookId, title) {
                try {
                    bookId = parseInt(bookId);
                } catch (e) {
                    return { success: false, message: "Invalid ID. Please enter a number." };
                }
                
                if (this.books[bookId]) {
                    return { success: false, message: "Book ID already exists." };
                }
                
                if (!title.trim()) {
                    return { success: false, message: "Title cannot be empty." };
                }
                
                this.books[bookId] = title.trim();
                this.bookStatus[bookId] = true;
                this.saveData();
                
                return { 
                    success: true, 
                    message: `Book added successfully: ID=${bookId}, Title='${title}'` 
                };
            }
            
            viewBooks() {
                const bookList = [];
                
                if (Object.keys(this.books).length === 0) {
                    return { 
                        success: true, 
                        message: "No books in the library yet.", 
                        books: [] 
                    };
                }
                
                for (const [id, title] of Object.entries(this.books)) {
                    const status = this.bookStatus[id] ? "Available" : "Issued";
                    bookList.push({
                        id: parseInt(id),
                        title: title,
                        status: status
                    });
                }
                
                return { success: true, books: bookList };
            }
            
            issueBook(bookId) {
                try {
                    bookId = parseInt(bookId);
                } catch (e) {
                    return { success: false, message: "Invalid ID. Please enter a number." };
                }
                
                if (!this.books[bookId]) {
                    return { success: false, message: "Book ID not found." };
                }
                
                if (this.bookStatus[bookId]) {
                    this.bookStatus[bookId] = false;
                    this.saveData();
                    return { 
                        success: true, 
                        message: `Book issued successfully: ${this.books[bookId]}` 
                    };
                } else {
                    return { success: false, message: "Book is already issued." };
                }
            }
            
            returnBook(bookId) {
                try {
                    bookId = parseInt(bookId);
                } catch (e) {
                    return { success: false, message: "Invalid ID. Please enter a number." };
                }
                
                if (!this.books[bookId]) {
                    return { success: false, message: "Book ID not found." };
                }
                
                if (!this.bookStatus[bookId]) {
                    this.bookStatus[bookId] = true;
                    this.saveData();
                    return { 
                        success: true, 
                        message: `Book returned successfully: ${this.books[bookId]}` 
                    };
                } else {
                    return { success: false, message: "That book was not issued." };
                }
            }
            
            generateReport() {
                const total = Object.keys(this.books).length;
                const issued = Object.values(this.bookStatus).filter(status => !status).length;
                const available = total - issued;
                
                return {
                    success: true,
                    total: total,
                    issued: issued,
                    available: available
                };
            }
        }

        // Initialize the library system
        const library = new LibrarySystem();

        // Frontend functions
        document.addEventListener('DOMContentLoaded', function() {
            updateStats();
        });
        
        function openModal(modalId) {
            document.getElementById(modalId).style.display = 'flex';
        }
        
        function closeModal(modalId) {
            document.getElementById(modalId).style.display = 'none';
            clearMessage();
        }
        
        function clearMessage() {
            document.getElementById('message-area').innerHTML = '';
        }
        
        function showMessage(message, type) {
            const messageArea = document.getElementById('message-area');
            messageArea.innerHTML = `
                <div class="alert alert-${type}">
                    ${message}
                </div>
            `;
            
            // Auto-hide success messages after 5 seconds
            if (type === 'success') {
                setTimeout(() => {
                    clearMessage();
                }, 5000);
            }
        }
        
        function updateStats() {
            const report = library.generateReport();
            
            if (report.success) {
                document.getElementById('total-books').textContent = report.total;
                document.getElementById('available-books').textContent = report.available;
                document.getElementById('issued-books').textContent = report.issued;
            }
        }
        
        function addBook() {
            const bookId = document.getElementById('bookId').value;
            const bookTitle = document.getElementById('bookTitle').value;
            
            if (!bookId || !bookTitle) {
                showMessage('Please fill in all fields', 'error');
                return;
            }
            
            const result = library.addBook(bookId, bookTitle);
            
            if (result.success) {
                showMessage(result.message, 'success');
                closeModal('addBookModal');
                document.getElementById('bookId').value = '';
                document.getElementById('bookTitle').value = '';
                updateStats();
            } else {
                showMessage(result.message, 'error');
            }
        }
        
        function viewBooks() {
            document.getElementById('books-table').style.display = 'block';
            document.getElementById('report-container').style.display = 'none';
            
            const result = library.viewBooks();
            const tbody = document.getElementById('books-tbody');
            tbody.innerHTML = '';
            
            if (result.books.length === 0) {
                tbody.innerHTML = `
                    <tr>
                        <td colspan="3">
                            <div class="empty-state">
                                <i class="fas fa-book"></i>
                                <h3>No Books Available</h3>
                                <p>Add some books to get started with your library</p>
                            </div>
                        </td>
                    </tr>
                `;
                return;
            }
            
            result.books.forEach(book => {
                const row = document.createElement('tr');
                row.innerHTML = `
                    <td>${book.id}</td>
                    <td>${book.title}</td>
                    <td class="status-${book.status.toLowerCase()}">${book.status}</td>
                `;
                tbody.appendChild(row);
            });
            
            showMessage(`Displaying ${result.books.length} books`, 'success');
        }
        
        function issueBook() {
            const bookId = document.getElementById('issueBookId').value;
            
            if (!bookId) {
                showMessage('Please enter a book ID', 'error');
                return;
            }
            
            const result = library.issueBook(bookId);
            
            if (result.success) {
                showMessage(result.message, 'success');
                closeModal('issueBookModal');
                document.getElementById('issueBookId').value = '';
                updateStats();
            } else {
                showMessage(result.message, 'error');
            }
        }
        
        function returnBook() {
            const bookId = document.getElementById('returnBookId').value;
            
            if (!bookId) {
                showMessage('Please enter a book ID', 'error');
                return;
            }
            
            const result = library.returnBook(bookId);
            
            if (result.success) {
                showMessage(result.message, 'success');
                closeModal('returnBookModal');
                document.getElementById('returnBookId').value = '';
                updateStats();
            } else {
                showMessage(result.message, 'error');
            }
        }
        
        function generateReport() {
            document.getElementById('books-table').style.display = 'none';
            document.getElementById('report-container').style.display = 'block';
            
            const result = library.generateReport();
            
            if (result.success) {
                document.getElementById('report-total').textContent = result.total;
                document.getElementById('report-available').textContent = result.available;
                document.getElementById('report-issued').textContent = result.issued;
                
                // Create chart
                const chart = document.getElementById('report-chart');
                chart.innerHTML = '';
                
                if (result.total > 0) {
                    const availableHeight = (result.available / result.total) * 150;
                    const issuedHeight = (result.issued / result.total) * 150;
                    
                    const availableBar = document.createElement('div');
                    availableBar.className = 'chart-bar';
                    availableBar.style.height = `${availableHeight}px`;
                    availableBar.style.background = '#4cc9f0';
                    availableBar.innerHTML = `
                        <div class="chart-value">${result.available}</div>
                        <div class="chart-label">Available</div>
                    `;
                    
                    const issuedBar = document.createElement('div');
                    issuedBar.className = 'chart-bar';
                    issuedBar.style.height = `${issuedHeight}px`;
                    issuedBar.style.background = '#f72585';
                    issuedBar.innerHTML = `
                        <div class="chart-value">${result.issued}</div>
                        <div class="chart-label">Issued</div>
                    `;
                    
                    chart.appendChild(availableBar);
                    chart.appendChild(issuedBar);
                }
                
                showMessage('Report generated successfully', 'success');
            } else {
                showMessage('Error generating report', 'error');
            }
        }
    </script>
</body>
</html>