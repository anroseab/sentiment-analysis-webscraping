const ctx = document.getElementById("aspectChart");

new Chart(ctx, {
  type: "bar",
  data: {
    labels: Object.keys(aspectData),
    datasets: [{
      label: "Aspect Count",
      data: Object.values(aspectData),
      backgroundColor: "#22c55e"
    }]
  }
});
