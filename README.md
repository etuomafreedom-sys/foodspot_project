# 🍔 SpotFinder — Local Food Spots & Daily Specials Directory

SpotFinder is a web application built with **Django** that helps users discover local food spots, filter by food categories, search by location or name, and view daily specials. Built with clean, maintainable Django **Class-Based Views (CBVs)** and styled with **Bootstrap 5**.

---

## ✨ Features

- 🔍 **Search Functionality:** Search food spots by name, description, or location using Django `Q` objects.
- 🏷️ **Category Filtering:** Dynamic category pills allowing users to instantly filter spots (e.g., Coffee, Burgers, BBQ).
- 🏷️ **Daily Specials:** Linked foreign key models displaying real-time special deals for each spot.
- ⚡ **Class-Based Views (CBVs):** Clean, modular views powered by Django's generic `ListView`.
- 📱 **Responsive UI:** Modern, mobile-friendly interface built with Bootstrap 5 cards and badges.
- 🛠️ **Admin Management:** Fully customized Django Admin dashboard with prepopulated slugs and custom search/filters.

---

## 🏗️ Data Models

- **`Category`**: Stores food categories with slug-based URL routing.
- **`FoodSpot`**: Stores venue details, location, price range (`$`, `$$`, `$$$`), and open status.
- **`DailySpecial`**: One-to-Many relationship linked to `FoodSpot` for daily discount deals.

---

## 🛠️ Tech Stack

- **Backend:** Python 3, Django
- **Frontend:** HTML5, CSS3, Bootstrap 5
- **Database:** SQLite3

---

## 🚀 Quickstart Guide

### 1. Clone the repository
```bash
git clone [https://github.com/etuomafreedom-sys/foodspot_project.git](https://github.com/etuomafreedom-sys/foodspot_project.git)
cd foodspot_project
