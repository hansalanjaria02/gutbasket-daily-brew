var params = new URLSearchParams(location.search);
var file = params.get("product") || "product1.json";

function stars(n) {
  return "★".repeat(n) + "☆".repeat(5 - n);
}

function li(text) {
  return "<li>" + text + "</li>";
}

function faqItem(f) {
  return "<details><summary>" + f.q + "</summary><p>" + f.a + "</p></details>";
}

function reviewItem(r) {
  return '<div class="review"><b>' + r.name + "</b> " + stars(r.rating) + "<p>" + r.text + "</p></div>";
}

async function loadProduct() {
  var res = await fetch(file);
  var p = await res.json();
  document.title = p.name;
  var off = Math.round((1 - p.price / p.mrp) * 100);

  var html = "";
  html += "<h1>" + p.name + "</h1>";
  html += '<div><span class="price">Rs ' + p.price + "</span>";
  html += '<span class="mrp">Rs ' + p.mrp + "</span>";
  html += '<span class="off">' + off + "% off</span></div>";
  html += "<section><h2>Benefits</h2><ul>" + p.benefits.map(li).join("") + "</ul></section>";
  html += "<section><h2>Ingredients</h2><p>" + p.ingredients + "</p></section>";
  html += "<section><h2>How to serve</h2><p>" + p.how_to_serve + "</p></section>";
  html += "<section><h2>FAQs</h2>" + p.faqs.map(faqItem).join("") + "</section>";
  html += "<section><h2>Reviews</h2>" + p.reviews.map(reviewItem).join("") + "</section>";
  html += "<button>Add to cart</button>";

  document.getElementById("product").innerHTML = html;
}

async function loadBanner() {
  var res = await fetch("offer.json");
  var o = await res.json();
  var today = new Date().toISOString().slice(0, 10);
  var banner = document.getElementById("banner");
  if (today >= o.start && today <= o.end) {
    banner.textContent = o.text;
  } else {
    banner.style.display = "none";
  }
}

loadProduct();
loadBanner();