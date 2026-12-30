
let salesChart = null;
let categoryChart = null;

const loading = document.getElementById("loading");
const empty = document.getElementById("empty");
const error = document.getElementById("error");

async function loadDashboard(months = 6) {

    loading.hidden = false;
    empty.hidden = true;
    error.hidden = true;

    try {
        const response = await fetch(
            `${apiUrl}?months=${months}`
        );

        if (!response.ok) {
            throw new Error("API request failed");
        }

        const data = await response.json();

        document.getElementById("revenue").textContent =
            "₹" + Number(data.revenue).toLocaleString("en-IN");

        document.getElementById("orders").textContent =
            data.total_orders;

        if (salesChart) salesChart.destroy();
        if (categoryChart) categoryChart.destroy();

        const hasData =
            data.monthly_sales.length > 0 ||
            data.category_sales.length > 0;

        if (!hasData) {
            empty.hidden = false;
            return;
        }

        salesChart = new Chart(
            document.getElementById("salesChart"),
            {
                type: "line",
                data: {
                    labels: data.monthly_sales.map(
                        item => item.month
                    ),
                    datasets: [{
                        label: "Revenue",
                        data: data.monthly_sales.map(
                            item => item.revenue
                        ),
                        borderColor: "#2563eb",
                        backgroundColor: "rgba(37,99,235,.12)",
                        fill: true,
                        tension: 0.35
                    }]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: false
                }
            }
        );

        categoryChart = new Chart(
            document.getElementById("categoryChart"),
            {
                type: "doughnut",
                data: {
                    labels: data.category_sales.map(
                        item => item.category
                    ),
                    datasets: [{
                        data: data.category_sales.map(
                            item => item.revenue
                        ),
                        backgroundColor: [
                            "#2563eb",
                            "#10b981",
                            "#f59e0b",
                            "#ef4444",
                            "#8b5cf6",
                            "#64748b"
                        ]
                    }]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: false
                }
            }
        );

    } catch (err) {
        console.error(err);
        error.hidden = false;

    } finally {
        loading.hidden = true;
    }
}

document.querySelectorAll("[data-months]").forEach(button => {

    button.addEventListener("click", () => {

        document.querySelector(".active")?.classList.remove("active");

        button.classList.add("active");

        loadDashboard(button.dataset.months);
    });

});

loadDashboard(6);
