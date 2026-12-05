
const productContainer = document.getElementById("product-container");
const productSelect = document.getElementById("product-select");

// Load selected product
async function loadProduct(fileName) {
    try {
        const response = await fetch(`data/${fileName}`);

        if (!response.ok) {
            throw new Error("Unable to load product data");
        }

        const product = await response.json();

        displayProduct(product);

    } catch (error) {
        productContainer.innerHTML =
            "<p>Unable to load product details.</p>";

        console.error("Product loading error:", error);
    }
}

// Display product details
function displayProduct(product) {
    productContainer.innerHTML = `
        <div class="product-card">

            <div class="product-image">
                <img
                    src="${product.image}"
                    alt="${product.name}"
                >
            </div>

            <div class="product-details">

                <h2>${product.name}</h2>

                <p class="subtitle">
                    ${product.subtitle}
                </p>

                <p class="rating">
                    ⭐ ${product.rating} / 5
                    (${product.reviewCount} reviews)
                </p>

                <p class="pack">${product.pack}</p>

                <div class="price">
                    <span>₹${product.price}</span>
                    <del>₹${product.mrp}</del>
                </div>

                <h3>Why You'll Love It</h3>
                <ul>
                    ${product.benefits.map(item => `
                        <li>${item}</li>
                    `).join("")}
                </ul>

                <h3>Ingredients</h3>
                <ul>
                    ${product.ingredients.map(item => `
                        <li>${item}</li>
                    `).join("")}
                </ul>

                <h3>How to Serve</h3>
                <ul>
                    ${product.serving.map(item => `
                        <li>${item}</li>
                    `).join("")}
                </ul>

                <h3>Frequently Asked Questions</h3>

                ${product.faqs.map(faq => `
                    <div class="faq">
                        <strong>${faq.question}</strong>
                        <p>${faq.answer}</p>
                    </div>
                `).join("")}

                <h3>Customer Reviews</h3>

                ${product.reviews.map(review => `
                    <div class="review">
                        <strong>${review.name}</strong>
                        <p>⭐ ${review.rating} / 5</p>
                        <p>${review.comment}</p>
                    </div>
                `).join("")}

            </div>
        </div>
    `;
}

// Change product when dropdown selection changes
productSelect.addEventListener("change", function () {
    loadProduct(this.value);
});

// Load first product by default
loadProduct("classic-cold-brew.json");


// Load offer banner from configuration file
async function loadOffer() {
    try {
        const response = await fetch("config/offer.json");

        if (!response.ok) {
            throw new Error("Unable to load offer configuration");
        }

        const offer = await response.json();

        // Get today's local date
        const now = new Date();

        const today =
            `${now.getFullYear()}-${String(now.getMonth() + 1).padStart(2, "0")}-${String(now.getDate()).padStart(2, "0")}`;

        // Display offer only within its active dates
        if (today >= offer.startDate && today <= offer.endDate) {

            const banner = document.createElement("div");

            banner.className = "offer-banner";

            banner.innerHTML = `
                <p>${offer.message}</p>
                <strong>Use Code: ${offer.code}</strong>
            `;

            document.querySelector("header").after(banner);

            console.log("Offer is active");

        } else {
            console.log("Offer is not active");
        }

    } catch (error) {
        console.error("Offer loading error:", error);
    }
}

// Load offer
loadOffer();
