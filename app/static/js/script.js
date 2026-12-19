const byId = id => document.getElementById(id);

let allBooks = [];
let notificationTimer;

function notify(message, error = false) {
    const box = byId("notification");
    box.textContent = message;
    box.style.background = error ? "#b91c1c" : "#166534";
    box.style.display = "block";

    clearTimeout(notificationTimer);
    notificationTimer = setTimeout(() => {
        box.style.display = "none";
    }, 5000);
}

async function api(url, options = {}) {
    const response = await fetch(url, {
        cache: "no-store",
        ...options
    });

    const data = await response.json();

    if (!response.ok) {
        throw new Error(data.error || "Request failed");
    }

    return data;
}

async function checkHealth() {
    const status = byId("health");

    try {
        const data = await api("/api/health");

        status.textContent = "System: " + data.status;
        status.className = data.status === "UP" ? "up" : "down";

    } catch (error) {
        status.textContent = "System unavailable";
        status.className = "down";
    }
}

function displayBooks() {
    const query = byId("search").value.toLowerCase();

    const books = allBooks.filter(book =>
        [book.title, book.author, book.book_id]
            .some(value => String(value || "")
                .toLowerCase().includes(query))
    );

    const table = byId("bookList");
    table.replaceChildren();

    books.forEach(book => {
        const row = document.createElement("tr");

        [
            book.book_id,
            book.title,
            book.author,
            book.available_copies + " / " + book.total_copies
        ].forEach(value => {
            const cell = document.createElement("td");
            cell.textContent = value;
            row.appendChild(cell);
        });

        table.appendChild(row);
    });

    if (books.length === 0) {
        const row = document.createElement("tr");
        const cell = document.createElement("td");
        cell.colSpan = 4;
        cell.textContent = "No books found";
        row.appendChild(cell);
        table.appendChild(row);
    }
}

async function loadBooks() {
    try {
        const data = await api("/api/books");

        allBooks = data.books;

        byId("totalBooks").textContent = data.count;

        byId("totalCopies").textContent = allBooks.reduce(
            (sum, book) => sum + Number(book.total_copies), 0
        );

        byId("availableCopies").textContent = allBooks.reduce(
            (sum, book) => sum + Number(book.available_copies), 0
        );

        displayBooks();

    } catch (error) {
        notify(error.message, true);
    }
}

function connectForm(formId, endpoint) {
    byId(formId).addEventListener("submit", async event => {
        event.preventDefault();

        const form = event.target;
        const button = form.querySelector("button");
        const data = Object.fromEntries(new FormData(form));

        if ("total_copies" in data) {
            data.total_copies = Number(data.total_copies);
        }

        button.disabled = true;

        try {
            const result = await api(endpoint, {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify(data)
            });

            notify(result.message || "Operation successful");
            form.reset();
            await loadBooks();

        } catch (error) {
            notify(error.message, true);

        } finally {
            button.disabled = false;
        }
    });
}

connectForm("addBook", "/api/books");
connectForm("registerUser", "/api/users");
connectForm("borrowBook", "/api/borrow");
connectForm("returnBook", "/api/return");

byId("findUser").addEventListener("submit", async event => {
    event.preventDefault();

    const data = new FormData(event.target);
    const id = encodeURIComponent(data.get("user_id"));

    try {
        const user = await api("/api/users/" + id);
        byId("userDetails").textContent =
            JSON.stringify(user, null, 2);

    } catch (error) {
        byId("userDetails").textContent = "";
        notify(error.message, true);
    }
});

byId("search").addEventListener("input", displayBooks);

checkHealth();
loadBooks();

setInterval(checkHealth, 30000);
