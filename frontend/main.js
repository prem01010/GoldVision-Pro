const API = "http://127.0.0.1:8000";

document.addEventListener("DOMContentLoaded", () => {

    const priceEl = document.getElementById("price");
    const predictionEl = document.getElementById("prediction");
    const newsEl = document.getElementById("news");
    const journalEl = document.getElementById("journal");
    const livePnlEl = document.getElementById("livePnl");
    const pnlHistoryEl = document.getElementById("pnlHistory");

    const tradeBtn = document.getElementById("tradeBtn");
    const trailBtn = document.getElementById("trailBtn");

    // ================= SAFE FETCH =================
    async function safeFetch(url, options = {}) {
        try {
            const res = await fetch(url, options);
            if (!res.ok) throw new Error(`Server error ${res.status}`);
            return await res.json();
        } catch (err) {
            console.error("API Error:", err.message);
            return null;
        }
    }

    // ================= EXECUTE TRADE =================
    if (tradeBtn) {
        tradeBtn.addEventListener("click", async () => {

            tradeBtn.disabled = true;
            tradeBtn.innerText = "Executing...";

            const data = await safeFetch(`${API}/trade/execute`, {
                method: "POST"
            });

            tradeBtn.disabled = false;
            tradeBtn.innerText = "Execute Trade";

            alert(data?.status || "Trade response received");

            loadJournal();
            loadLivePnL();
        });
    }

    // ================= TRAILING =================
    if (trailBtn) {
        trailBtn.addEventListener("click", async () => {

            trailBtn.disabled = true;
            trailBtn.innerText = "Updating...";

            const data = await safeFetch(`${API}/trade/trailing`, {
                method: "POST"
            });

            trailBtn.disabled = false;
            trailBtn.innerText = "Update Trailing SL";

            alert(data?.status || "Trailing updated");

            loadLivePnL();
        });
    }

    // ================= PRICE =================
    async function loadPrice() {
        const data = await safeFetch(`${API}/market/price`);
        if (!priceEl) return;

        if (!data?.bid || !data?.ask) {
            priceEl.innerHTML = "Price unavailable";
            return;
        }

        priceEl.innerHTML =
            `<span style="color:#00ff66">Bid: ${data.bid}</span> |
             <span style="color:#ff4444">Ask: ${data.ask}</span>`;
    }

    // ================= PREDICTION =================
    async function loadPrediction() {
        const data = await safeFetch(`${API}/prediction`);
        if (!predictionEl) return;

        if (!data?.signal) {
            predictionEl.innerHTML = "Prediction unavailable";
            return;
        }

        let color = "#ffaa00";
        if (data.signal === "BUY") color = "#00ff66";
        if (data.signal === "SELL") color = "#ff4444";

        predictionEl.innerHTML = `
            <div style="color:${color}; font-weight:bold;">
                Signal: ${data.signal}
            </div>
            <div>Confidence: ${Number(data.confidence || 0).toFixed(2)}%</div>
            <div>SL: ${data.sl ?? "-"}</div>
            <div>TP: ${data.tp ?? "-"}</div>
        `;
    }

    // ================= NEWS =================
    async function loadNews() {
        const data = await safeFetch(`${API}/news`);
        if (!newsEl) return;

        if (!data?.title) {
            newsEl.innerHTML = "No news available";
            return;
        }

        let sentimentColor = "#ffaa00";
        if (data.sentiment === "bullish") sentimentColor = "#00ff66";
        if (data.sentiment === "bearish") sentimentColor = "#ff4444";

        newsEl.innerHTML = `
            <div style="font-weight:bold;">${data.title}</div>
            <div style="color:${sentimentColor};">
                Sentiment: ${data.sentiment}
            </div>
        `;
    }

    // ================= LIVE PNL =================
    async function loadLivePnL() {
        const data = await safeFetch(`${API}/trade/live`);
        if (!livePnlEl) return;

        if (!data) {
            livePnlEl.innerHTML = "PnL unavailable";
            return;
        }

        const pnl = data.floating_pnl || 0;
        const color = pnl >= 0 ? "#00ff66" : "#ff4444";

        livePnlEl.innerHTML = `
            <div style="font-size:18px; font-weight:bold; color:${color};">
                ${pnl} USD
            </div>
        `;
    }

    // ================= CLOSED PNL HISTORY =================
    async function loadPnLHistory() {
        const data = await safeFetch(`${API}/trade/pnl-history`);
        if (!pnlHistoryEl) return;

        pnlHistoryEl.innerHTML = "";

        if (!Array.isArray(data) || data.length === 0) {
            pnlHistoryEl.innerHTML = `
                <tr>
                    <td colspan="4" style="text-align:center;">
                        No closed trades
                    </td>
                </tr>
            `;
            return;
        }

        data.forEach(trade => {
            const color = trade.profit >= 0 ? "#00ff66" : "#ff4444";

            pnlHistoryEl.innerHTML += `
                <tr>
                    <td>${trade.ticket}</td>
                    <td>${trade.type}</td>
                    <td style="color:${color}; font-weight:bold;">
                        ${trade.profit}
                    </td>
                    <td>${trade.time}</td>
                </tr>
            `;
        });
    }

    // ================= JOURNAL =================
    async function loadJournal() {
        const data = await safeFetch(`${API}/trade/history`);
        if (!journalEl) return;

        journalEl.innerHTML = "";

        if (!Array.isArray(data) || data.length === 0) {
            journalEl.innerHTML = `
                <tr>
                    <td colspan="5" style="text-align:center;">
                        No trades yet
                    </td>
                </tr>
            `;
            return;
        }

        data.forEach(trade => {
            journalEl.innerHTML += `
                <tr>
                    <td>${trade.ticket ?? "-"}</td>
                    <td>${trade.entry ?? "-"}</td>
                    <td>${trade.sl ?? "-"}</td>
                    <td>${trade.tp ?? "-"}</td>
                    <td>${trade.time ?? "-"}</td>
                </tr>
            `;
        });
    }

    // ================= AUTO REFRESH =================
    loadPrice();
    loadPrediction();
    loadNews();
    loadJournal();
    loadLivePnL();
    loadPnLHistory();

    setInterval(loadPrice, 3000);
    setInterval(loadPrediction, 5000);
    setInterval(loadNews, 10000);
    setInterval(loadJournal, 7000);
    setInterval(loadLivePnL, 2000);
    setInterval(loadPnLHistory, 10000);
});
