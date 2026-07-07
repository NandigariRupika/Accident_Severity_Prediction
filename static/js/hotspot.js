// Initialize map centered on India
var map = L.map('map').setView([22.9734, 78.6569], 5);

// OpenStreetMap Layer
L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
    attribution: '© OpenStreetMap contributors'
}).addTo(map);


// 🔥 Fetch hotspots from Django backend
fetch('/get_hotspots/')
    .then(response => response.json())
    .then(data => {

        data.forEach(function (spot) {

            var color;

            if (spot.risk === "Critical") color = "red";
            else if (spot.risk === "High") color = "orange";
            else if (spot.risk === "Medium") color = "yellow";
            else color = "green";

            var marker = L.circleMarker([spot.lat, spot.lon], {
                radius: 10,
                fillColor: color,
                color: "#000",
                weight: 1,
                opacity: 1,
                fillOpacity: 0.8
            }).addTo(map);

            marker.bindPopup(
                "<b>" + spot.city + "</b><br>" +
                "Risk Level: " + spot.risk + "<br>" +
                "Confidence: " + spot.score + "%"
            );

        });

    })
    .catch(error => console.error("Error loading hotspots:", error));