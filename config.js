// Edit this file. No other file needs to change.
window.SHOP = {
  name: "Swarna Nagalu", // your shop name
  whatsapp: "919317142434", // country code + number, digits only, e.g. "91XXXXXXXXXX"
  sample: true,          // set to false once the details are yours
  // Rates now update automatically twice a day (rates.json, from scripts/update_rates.py).
  // These numbers are only a backup, used if rates.json cannot be loaded.
  rates: {
    date: "24 Dec 2026",
    gold24: 12612,
    gold22: 11561,
    gold18: 9441,
    silver: 160,
    platinum: 5678
  },
  // FIND A STORE: fill these in and the "Find a store" section shows them.
  store: {
    address: "",   // e.g. "12-3-45, Main Road, Vijayawada, Andhra Pradesh 520001"
    hours: "",     // e.g. "Mon-Sat 10:00 AM - 8:30 PM, Sun 11:00 AM - 7:00 PM"
    map: ""        // optional: your Google Maps link
  },
  // MODELS WEARING THE JEWELLERY: put photos in images/models/ and list them here.
  // collection: "bridal", "temple" or "daily" also uses the photo on that collection banner.
  models: [
    // { file: "images/models/bridal.jpg", name: "Bridal choker and vaddanam", collection: "bridal" },
    { file: "images/models/bridal.jpg", name: "Vivaha bridal set", collection: "bridal" },
    { file: "images/models/temple.jpg", name: "Lakshmi temple haram", collection: "temple" },
    { file: "images/models/jhumka.jpg", name: "Ruby jhumkas" },
    { file: "images/models/bangles.jpg", name: "Bridal kadas" },
    { file: "images/models/daily.jpg", name: "Everyday gold chain", collection: "daily" },
  ],
  photos: [
    // Put your photos in an "images" folder next to this file, then list them:
    // { file: "images/necklace1.jpg", name: "Lakshmi necklace", detail: "22K, 32 g" },
  ]
};
