# 🛕 Hare Krishna Mandir Guwahati — Understandable Local Website

An authentic, fully modular, understandable local website built for **Hare Krishna Mandir Guwahati (`hkmguwahati.org`)**.

---

## 🚀 How to Run & View

### Option 1: Double-Click Local Server (Recommended)
Double-click **`serve.bat`** (or execute `python serve.py` in your terminal).
- It opens **`http://localhost:8000`** in your default web browser.
- Live temple open/closed status, dynamic donation selectors, responsive sliders, and video modals will function seamlessly.

### Option 2: Direct Offline Browser Open
Double-click any `.html` file (e.g. `index.html`, `about.html`, `darshan.html`, `donate.html`) to open directly in Chrome, Edge, or Firefox. All assets, webfonts, and stylesheets are 100% self-contained locally.

---

## 📂 Understandable Architecture & Page Guide

| Page File | Purpose & Contents |
| :--- | :--- |
| **[`index.html`](file:///D:/Websites/HKMGuwahati%20Website/index.html)** | **Main Temple Portal & Homepage**<br>• Hero Banner Slider (Gita Jayanti, Annadanam, Prabhupada Books)<br>• Real-time Live Darshan Status Alert (Morning 4:30 AM–1:00 PM / Evening 4:15 PM–8:30 PM)<br>• Temple Overview & Core Initiatives summary<br>• Featured Seva cards with direct donation modal triggers<br>• Pure for Cure video story gallery (YouTube & local video support)<br>• Upcoming Vedic Festivals calendar |
| **[`about.html`](file:///D:/Websites/HKMGuwahati%20Website/about.html)** | **About HKM Guwahati**<br>• The story of the temple in Charaimari, North Guwahati on the Brahmaputra<br>• Vision, Mission, and Core Values<br>• Founder-Acharya Srila Prabhupada tribute and worldwide bhakti movement<br>• Presiding Deities: Sri Sri Radha Damodara, Sri Sri Nitai Gauranga, Sri Sri Krishna Balarama |
| **[`darshan.html`](file:///D:/Websites/HKMGuwahati%20Website/darshan.html)** | **Darshan & Aarti Timetable**<br>• Complete Pancharatrika daily schedule (Mangala Aarti, Tulasi Aarti, Shringar Darshan, Raj Bhoga, Dhoop Aarti, Sandhya Aarti, Sayana Aarti)<br>• Significance of each offering<br>• Temple visitor code of conduct, dress code, and free prasadam timings |
| **[`services.html`](file:///D:/Websites/HKMGuwahati%20Website/services.html)** | **Services & Community Initiatives**<br>• **Pure for Cure (PFC)**: Daily hospital meals at GMCH, BBCI, and AIIMS Guwahati<br>• **Krishna Aashraya**: Neighborhood home satsangs and congregational chanting<br>• **Gokul Value School**: Weekend moral and Vedic education for children<br>• **FOLK**: Youth empowerment and stress-management mentorship<br>• **Spiritual Tours**: Guided pilgrimages to Vrindavan, Mayapur, and Puri<br>• Volunteer registration |
| **[`books.html`](file:///D:/Websites/HKMGuwahati%20Website/books.html)** | **Vedic Bookstore**<br>• Deluxe *Bhagavad Gita As It Is* (700 verses with commentary)<br>• *Srimad Bhagavatam* (18 Volume Set) & *Sri Caitanya-caritamrta* (9 Volume Set)<br>• Small Books Great Wisdom Pack (Chant & Be Happy, Beyond Birth & Death)<br>• Regional Assamese language literature combos<br>• One-click WhatsApp ordering link |
| **[`donate.html`](file:///D:/Websites/HKMGuwahati%20Website/donate.html)** | **Sevas & 80G Tax Exemption**<br>• Transparent seva options: Hospital Meals (₹2,500), Nitya Sringar (₹1,500), Narasimha Havan (₹3,000), Brick Seva (₹5,000), Gita Daan (₹1,500), Sadhu Bhojan (₹2,100)<br>• Section 80G tax benefit details (50% deduction under IT Act)<br>• Official SBI Trust Bank Account Details for direct NEFT / RTGS / UPI transfers<br>• Interactive instant donation form |
| **[`contact.html`](file:///D:/Websites/HKMGuwahati%20Website/contact.html)** | **Contact & Visitor Guide**<br>• Temple postal address in North Guwahati (Kamrup District)<br>• Transit directions from Guwahati Railway Station, LGBI Airport, and IIT Guwahati<br>• Official contact phone numbers (+91 94350 10888) and emails<br>• Interactive inquiry form & FAQ accordion |

---

## 🎨 Design & Code Assets

- **Styles (`css/`):**
  - `css/style.css`: Unified brand design system with devotional maroon (`#8e181b`), saffron (`#d35400`), and gold (`#f39c12`) accents.
  - `css/bootstrap.min.css`: Clean grid, responsive containers, and modern typography.
  - `css/all.css` & `webfonts/`: FontAwesome icons stored locally.
- **Scripts (`js/`):**
  - `js/main.js`: Real-time temple open/closed calculation, smooth navigation, quick amount button toggles, and video modal handlers.
  - `js/webxdp.min.js`: WebX donation processing script extracted from `js.zip`.
  - `js/jquery.min.js` & `js/bootstrap.min.js`: Core UI frameworks.
- **Media (`images/`):**
  - Official logos, high-res hero banners, seva badges, real temple photo (`mandir hkm.webp`), and Pure for Cure meal photos (`Food With Compassion Thali.png`).
