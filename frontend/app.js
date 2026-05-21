const API = "http://127.0.0.1:5000/api";
let allProducts = [];

// BEEP SOUND
function playBeep() {
    const ctx = new (window.AudioContext || window.webkitAudioContext)();
    const oscillator = ctx.createOscillator();
    const gainNode = ctx.createGain();
    oscillator.connect(gainNode);
    gainNode.connect(ctx.destination);
    oscillator.type = "sine";
    oscillator.frequency.setValueAtTime(1800, ctx.currentTime);
    gainNode.gain.setValueAtTime(0.3, ctx.currentTime);
    gainNode.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + 0.3);
    oscillator.start(ctx.currentTime);
    oscillator.stop(ctx.currentTime + 0.3);
}

// SCANNER COLOR FEEDBACK
function setScannerBorder(color) {
    const reader = document.getElementById("reader");
    reader.style.border = `3px solid ${color}`;
    reader.style.boxShadow = `0 0 18px ${color}88`;
    reader.style.transition = "all 0.3s";
}

// NAV
function showPage(page, btn) {
    document.querySelectorAll('.page').forEach(p => {
        p.classList.remove('active');
        p.style.display = 'none';
    });
    document.querySelectorAll('.nav-btn').forEach(b => b.classList.remove('active'));
    const activePage = document.getElementById('page-' + page);
    activePage.classList.add('active');
    activePage.style.display = 'block';
    btn.classList.add('active');
    if (page === 'stores') loadStores();
    if (page === 'products') loadProducts();
}

// SCANNER
const html5QrCode = new Html5Qrcode("reader");
html5QrCode.start(
    { facingMode: "environment" },
    { fps: 10, qrbox: { width: 250, height: 250 } },
    (decoded) => {
        playBeep();
        setScannerBorder("#00e676");
        setTimeout(() => setScannerBorder("#ff5252"), 3000);
        html5QrCode.stop();
        searchBarcode(decoded);
    },
    () => {
        setScannerBorder("#ff5252");
    }
);

function searchBarcode(barcode) {
    const code = barcode || document.getElementById("barcode-input").value.trim();
    if (!code) return;
    document.getElementById("scanner-loading").classList.remove("hidden");
    document.getElementById("scanner-result").classList.add("hidden");
    document.getElementById("scanner-error").classList.add("hidden");

    fetch(`${API}/product/${code}`)
        .then(r => r.json())
        .then(data => {
            document.getElementById("scanner-loading").classList.add("hidden");
            if (data.error) {
                document.getElementById("scanner-error-msg").textContent = data.error;
                document.getElementById("scanner-error").classList.remove("hidden");
                return;
            }
            displayProduct(data);
        })
        .catch(() => {
            document.getElementById("scanner-loading").classList.add("hidden");
            document.getElementById("scanner-error-msg").textContent = "Cannot connect to server. Make sure backend is running.";
            document.getElementById("scanner-error").classList.remove("hidden");
        });
}

function displayProduct(data) {
    const p = data.product;
    const s = data.safety_analysis;

    document.getElementById("p-name").textContent = p.name;
    document.getElementById("p-brand").textContent = p.brand + " | " + p.category;
    document.getElementById("p-grade").textContent = p.nutrition_grade;
    document.getElementById("p-price").textContent = "₹" + p.price;
    document.getElementById("p-calories").textContent = p.calories + " kcal";
    document.getElementById("p-protein").textContent = p.protein + "g";
    document.getElementById("p-sugar").textContent = p.sugar + "g";
    document.getElementById("p-category").textContent = p.category;
    document.getElementById("p-ingredients").textContent = p.ingredients;

    const score = s.safety_score;
    const scoreBadge = document.getElementById("p-score");
    scoreBadge.textContent = score + "/10";
    scoreBadge.className = "score-badge";
    if (score >= 7) scoreBadge.classList.add("score-green");
    else if (score >= 4) scoreBadge.classList.add("score-yellow");
    else scoreBadge.classList.add("score-red");

    document.getElementById("p-verdict").textContent = s.verdict;
    document.getElementById("p-allergens").textContent = s.allergen_warnings;
    document.getElementById("p-additives").textContent = s.harmful_additives;
    document.getElementById("p-tip").textContent = s.health_tip;

    const storesDiv = document.getElementById("p-stores");
    storesDiv.innerHTML = "";
    if (data.store_locations.length === 0) {
        storesDiv.innerHTML = "<p>Not available in any store.</p>";
    } else {
        data.store_locations.forEach(loc => {
            storesDiv.innerHTML += `
            <div class="store-item">
                <h4>🏪 ${loc.store_name}</h4>
                <p>📍 ${loc.address}, ${loc.city}</p>
                <p>📞 ${loc.phone}</p>
                <p>🛒 Aisle: <strong>${loc.aisle}</strong> | Row: <strong>${loc.row}</strong></p>
                <p>Stock: <span class="${loc.stock > 0 ? 'in-stock' : 'out-stock'}">${loc.stock > 0 ? loc.stock + ' units available' : 'Out of Stock'}</span></p>
            </div>`;
        });
    }

    document.getElementById("scanner-result").classList.remove("hidden");
}

// CHAT
function quickPrompt(text) {
    document.getElementById("chat-input").value = text;
    sendChat();
}

function sendChat() {
    const input = document.getElementById("chat-input");
    const msg = input.value.trim();
    if (!msg) return;
    input.value = "";

    addMessage("user", msg);
    addMessage("ai", "Thinking...");

    fetch(`${API}/chat`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: msg })
    })
        .then(r => r.json())
        .then(data => {
            const msgs = document.querySelectorAll(".msg.ai");
            msgs[msgs.length - 1].querySelector(".msg-bubble").textContent = data.reply;
        })
        .catch(() => {
            const msgs = document.querySelectorAll(".msg.ai");
            msgs[msgs.length - 1].querySelector(".msg-bubble").textContent = "Error connecting to server.";
        });
}

function addMessage(role, text) {
    const div = document.createElement("div");
    div.className = `msg ${role}`;
    div.innerHTML = `<div class="msg-bubble">${text}</div>`;
    const messages = document.getElementById("chat-messages");
    messages.appendChild(div);
    messages.scrollTop = messages.scrollHeight;
}

// STORES
function loadStores() {
    fetch(`${API}/stores`)
        .then(r => r.json())
        .then(stores => {
            const div = document.getElementById("stores-list");
            div.innerHTML = "";
            stores.forEach(s => {
                div.innerHTML += `
                <div class="store-card">
                    <h3>🏪 ${s.name}</h3>
                    <p>📍 ${s.address}, ${s.city}</p>
                    <p>📞 ${s.phone}</p>
                </div>`;
            });
        });
}

// PRODUCTS
function loadProducts() {
    fetch(`${API}/products`)
        .then(r => r.json())
        .then(products => {
            allProducts = products;
            renderProducts(products);
        });
}

function renderProducts(products) {
    const div = document.getElementById("products-list");
    div.innerHTML = "";
    products.forEach(p => {
        div.innerHTML += `
        <div class="product-item" onclick="goToProduct('${p.barcode}')">
            <div>
                <h4>${p.name}</h4>
                <p>${p.brand} | ${p.category} | Cal: ${p.calories}</p>
            </div>
            <span class="price">₹${p.price}</span>
        </div>`;
    });
}

function filterProducts() {
    const q = document.getElementById("search-products").value.toLowerCase();
    const filtered = allProducts.filter(p =>
        p.name.toLowerCase().includes(q) ||
        p.category.toLowerCase().includes(q) ||
        p.brand.toLowerCase().includes(q)
    );
    renderProducts(filtered);
}

function goToProduct(barcode) {
    document.querySelectorAll('.page').forEach(p => p.classList.remove('active'));
    document.querySelectorAll('.nav-btn').forEach(b => b.classList.remove('active'));
    document.getElementById('page-scanner').classList.add('active');
    document.querySelectorAll('.nav-btn')[0].classList.add('active');
    document.getElementById("barcode-input").value = barcode;
    searchBarcode(barcode);
}
function handleImageUpload(event) {
    const file = event.target.files[0];
    if (!file) return;

    const reader = new FileReader();
    reader.onload = function (e) {
        const preview = document.getElementById("preview-img");
        preview.src = e.target.result;
        preview.style.display = "block";

        const base64 = e.target.result.split(",")[1];

        document.getElementById("scanner-loading").classList.remove("hidden");
        document.getElementById("scanner-result").classList.add("hidden");
        document.getElementById("scanner-error").classList.add("hidden");

        fetch(`${API}/analyze-image`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ image: base64 })
        })
            .then(r => r.json())
            .then(data => {
                document.getElementById("scanner-loading").classList.add("hidden");
                if (data.barcode) {
                    document.getElementById("barcode-input").value = data.barcode;
                    searchBarcode(data.barcode);
                } else {
                    document.getElementById("scanner-error-msg").textContent = data.message || "Could not identify product. Please enter barcode manually.";
                    document.getElementById("scanner-error").classList.remove("hidden");
                }
            })
            .catch(() => {
                document.getElementById("scanner-loading").classList.add("hidden");
                document.getElementById("scanner-error-msg").textContent = "Error analyzing image.";
                document.getElementById("scanner-error").classList.remove("hidden");
            });
    };
    reader.readAsDataURL(file);
}