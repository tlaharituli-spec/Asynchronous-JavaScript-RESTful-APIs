import os

# Create project folder
os.makedirs("weather_dashboard", exist_ok=True)

# -------------------- HTML --------------------
html = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Weather Dashboard</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>

<div class="container">

<h1>Weather Dashboard</h1>

<div class="search">
    <input type="text" id="city" placeholder="Enter city name">
    <button id="searchBtn">Search</button>
</div>

<div id="weather"></div>

</div>

<script src="script.js"></script>

</body>
</html>
"""

# -------------------- CSS --------------------
css = """
body{
    font-family:Arial,sans-serif;
    background:#f0f4f8;
    display:flex;
    justify-content:center;
    align-items:center;
    height:100vh;
}

.container{
    background:white;
    padding:30px;
    border-radius:10px;
    width:350px;
    box-shadow:0 0 10px rgba(0,0,0,.2);
}

input{
    width:70%;
    padding:10px;
}

button{
    padding:10px;
    cursor:pointer;
}

#weather{
    margin-top:20px;
}

.error{
    color:red;
}
"""

# -------------------- JavaScript --------------------
js = """
const apiKey = "YOUR_API_KEY";

const button = document.getElementById("searchBtn");
const weather = document.getElementById("weather");

button.addEventListener("click", async () => {

    const city = document.getElementById("city").value.trim();

    if(city===""){
        weather.innerHTML="<p class='error'>Enter a city name.</p>";
        return;
    }

    try{

        const response = await fetch(
            `https://api.openweathermap.org/data/2.5/weather?q=${city}&appid=${apiKey}&units=metric`
        );

        if(!response.ok){
            throw new Error("City not found");
        }

        const data = await response.json();

        weather.innerHTML = `
            <h2>${data.name}</h2>
            <p><strong>Temperature:</strong> ${data.main.temp} °C</p>
            <p><strong>Humidity:</strong> ${data.main.humidity}%</p>
            <p><strong>Wind Speed:</strong> ${data.wind.speed} m/s</p>
            <p><strong>Weather:</strong> ${data.weather[0].description}</p>
        `;

    }

    catch(error){

        weather.innerHTML=
        `<p class="error">${error.message}</p>`;

    }

});
"""

# Write files
with open("weather_dashboard/index.html", "w", encoding="utf-8") as f:
    f.write(html)

with open("weather_dashboard/style.css", "w", encoding="utf-8") as f:
    f.write(css)

with open("weather_dashboard/script.js", "w", encoding="utf-8") as f:
    f.write(js)

print("=" * 50)
print("Weather Dashboard project created successfully!")
print("Folder: weather_dashboard")
print("=" * 50)
print("Files:")
print("  index.html")
print("  style.css")
print("  script.js")
print()
print("Replace YOUR_API_KEY in script.js with your")
print("OpenWeatherMap API key before running.")
