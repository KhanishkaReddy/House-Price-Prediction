const form = document.getElementById("predictionForm");
const result = document.getElementById("result");

form.addEventListener("submit", async function(event) {
    event.preventDefault();

    const houseData = {
        number_of_bedrooms: Number(document.getElementById("number_of_bedrooms").value),
        number_of_bathrooms: Number(document.getElementById("number_of_bathrooms").value),
        living_area: Number(document.getElementById("living_area").value),
        lot_area: Number(document.getElementById("lot_area").value),
        number_of_floors: Number(document.getElementById("number_of_floors").value),
        waterfront_present: Number(document.getElementById("waterfront_present").value),
        number_of_views: Number(document.getElementById("number_of_views").value),
        condition_of_house: Number(document.getElementById("condition_of_house").value),
        grade_of_house: Number(document.getElementById("grade_of_house").value),
        area_of_house_excluding_basement: Number(document.getElementById("area_of_house_excluding_basement").value),
        area_of_basement: Number(document.getElementById("area_of_basement").value),
        built_year: Number(document.getElementById("built_year").value),
        renovation_year: Number(document.getElementById("renovation_year").value),
        latitude: Number(document.getElementById("latitude").value),
        longitude: Number(document.getElementById("longitude").value),
        living_area_renov: Number(document.getElementById("living_area_renov").value),
        lot_area_renov: Number(document.getElementById("lot_area_renov").value),
        number_of_schools_nearby: Number(document.getElementById("number_of_schools_nearby").value),
        distance_from_airport: Number(document.getElementById("distance_from_airport").value)
    };

    const response = await fetch("http://127.0.0.1:8000/predict", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(houseData)
    });

    const data = await response.json();

    result.textContent = "Predicted Price: ₹" + data.predicted_price;
});