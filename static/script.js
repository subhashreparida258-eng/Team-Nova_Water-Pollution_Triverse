var map = L.map('map').setView([17.4, 78.5], 11);

L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png')
.addTo(map);


    async function scan() {
    const response = await fetch("/scan");
    const data = await response.json();

    const display = document.getElementById("results-display");
    display.innerHTML = ""; // Clear "No scan performed" text

    data.forEach(loc => {
        display.innerHTML += <p>Pollution: ${loc.pollution}% at ${loc.lat}, ${loc.lon}</p>;
        // If you have a Leaflet map initialized as 'map':
        L.marker([loc.lat, loc.lon]).addTo(map)
            .bindPopup(Pollution: ${loc.pollution}%)
            .openPopup();
    });
}
    
    
    
    
    
    
    
    
    
    
    
   