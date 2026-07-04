# GlobalRack — MS Rack Manufacturer Website

An 18-page static website (home, gallery, about, contact + 14 product category pages)
with a working contact form that saves enquiries into a **Google Sheet**.

---

## 1. Open this in VS Code and run it

1. Unzip this folder and open it in VS Code (`File → Open Folder`).
2. Open a terminal in VS Code (`` Ctrl+` ``) and run:

   ```bash
   npm install
   npm start
   ```

3. Open **http://localhost:3000** in your browser. The whole site works immediately —
   including the contact form (it will save leads into `leads-backup.csv` in this folder
   until you connect Google Sheets — see step 3 below).

That's it — no other setup is required to see the site running.

---

## 2. Project structure

```
globalrack-site/
├── site_data.py          ← EDIT THIS to change company name/phone/products/text
├── build_site.py         ← generates all HTML pages from site_data.py
├── generate_placeholder_images.py  ← generates the placeholder product photos
├── server.js             ← Node/Express server + Google Sheets integration
├── package.json
├── .env.example           ← copy to .env and fill in Google Sheets credentials
├── public/                ← the actual website (this is what gets served)
│   ├── index.html, about.html, gallery.html, contact.html
│   ├── heavy-duty-racks.html, kitchen-racks.html, ... (14 product pages)
│   ├── css/style.css
│   ├── js/main.js
│   └── images/products/  ← product photos live here
└── leads-backup.csv       ← auto-created; every enquiry is always saved here too
```

### Changing text, phone number, prices, products
Everything editable lives in **`site_data.py`** (company name, phone, email, address,
product descriptions, features, height options). After editing it, rebuild the HTML:

```bash
python3 build_site.py
```

Refresh your browser — no server restart needed, it's just static files.

---

## 3. Replacing the placeholder images with real HD photos

Right now every product photo is an auto-generated placeholder graphic (industrial
grey background + product name) so the site looks complete out of the box. **These are
not real photos** — swap them out:

1. Go to `public/images/products/`.
2. Each file is named `<category-slug>-<number>.jpg`, e.g. `heavy-duty-racks-1.jpg`,
   `heavy-duty-racks-2.jpg`, `supermarket-display-racks-1.jpg`, etc.
3. Replace each file with a **real HD photo of that rack, using the exact same
   filename**. The site will pick it up automatically — no code changes needed.

Where to get real photos:
- Actual photographs of the racks you manufacture (best option — genuine product photos
  build customer trust and are what most rack-manufacturer sites use).
- If you want AI-generated product renders instead, you can generate them with an image
  tool and save them with the matching filenames above. Keep the style consistent
  (similar angle/lighting) across a category so the gallery looks cohesive.

To add or remove how many photos a category has, change the `"images": 4` number for
that category in `site_data.py`, then re-run `python3 generate_placeholder_images.py`
for placeholders, or just add/remove your real files with matching numbering.

---

## 4. Google Sheets setup (so enquiries land in a spreadsheet)

This takes about 10 minutes, one time.

### Step A — Create the Google Sheet
1. Go to [sheets.google.com](https://sheets.google.com) and create a new blank sheet.
2. Rename it (e.g. "GlobalRack Website Leads").
3. In row 1, add these column headers: `timestamp | name | phone | email | city | product | message | page`
4. Copy the **Sheet ID** from the URL:
   `https://docs.google.com/spreadsheets/d/`**`THIS_LONG_ID_HERE`**`/edit`

### Step B — Create a Google Cloud service account
1. Go to [console.cloud.google.com](https://console.cloud.google.com) and create a new project
   (or use an existing one).
2. In the search bar, search **"Google Sheets API"** and click **Enable**.
3. Go to **APIs & Services → Credentials → Create Credentials → Service Account**.
4. Give it any name (e.g. "globalrack-sheets-writer") and click through to finish.
5. Click on the service account you just created → **Keys** tab → **Add Key → Create new
   key → JSON**. This downloads a `.json` file — keep it safe, it's a secret credential.
6. Open that JSON file. You need two values from it:
   - `client_email` → this is your `GOOGLE_SERVICE_ACCOUNT_EMAIL`
   - `private_key` → this is your `GOOGLE_PRIVATE_KEY` (long text starting with
     `-----BEGIN PRIVATE KEY-----`)

### Step C — Share the Sheet with the service account
1. Open your Google Sheet → click **Share**.
2. Paste in the `client_email` from the JSON file (looks like
   `something@your-project.iam.gserviceaccount.com`) and give it **Editor** access.
3. Click Send/Share.

### Step D — Fill in your `.env` file
1. In VS Code, duplicate `.env.example` and rename the copy to `.env`.
2. Fill in the four values:

   ```
   GOOGLE_SERVICE_ACCOUNT_EMAIL=the client_email from the JSON file
   GOOGLE_PRIVATE_KEY="the private_key from the JSON file, keep the quotes"
   GOOGLE_SHEET_ID=the long ID from your sheet's URL
   GOOGLE_SHEET_TAB_NAME=Sheet1
   ```

   Important: keep the private key wrapped in double quotes exactly as it appears in
   the JSON file (with the `\n` characters left as-is — the server converts them
   automatically).

3. Restart the server:

   ```bash
   npm start
   ```

   You should see `Google Sheets: connected ✔` in the terminal. Submit the contact form
   on the site (any page) and a new row will appear in your Google Sheet within seconds.

**Never commit or share your `.env` file or the downloaded JSON key** — they grant write
access to your sheet. `.gitignore` already excludes `.env` for you.

---

## 5. Deploying the site so it's live on the internet

Right now this runs on your own computer (`localhost`). To make it publicly reachable,
deploy `server.js` to a host that runs Node.js — for example Render, Railway, or a VPS.
The general steps on any of them:

1. Push this folder to a GitHub repository (`.env` will NOT be pushed, thanks to
   `.gitignore` — this is correct and safe).
2. Create a new "Web Service" pointing at that repo.
3. Set the build command to `npm install` and the start command to `npm start`.
4. In the host's dashboard, add the same four environment variables from your `.env`
   file (`GOOGLE_SERVICE_ACCOUNT_EMAIL`, `GOOGLE_PRIVATE_KEY`, `GOOGLE_SHEET_ID`,
   `GOOGLE_SHEET_TAB_NAME`) as "Environment Variables" / "Secrets" in that host's settings.
5. Point your domain (once you have one) at the host.

---

## 6. What the client asked for — where it's handled

| Client instruction | Where it's done |
|---|---|
| Sells all rack types, not just fruit/veg | 14 categories in `site_data.py` — heavy duty, medium duty, slotted angle, trolley basket, supermarket display, kitchen, cash counter, dumpbin, broom stand, chips rack, alligator bin, rice storage bin, wooden, fruit & veg |
| Front page: feature Supermarket Display Racks where "why us" was | Home page has a dedicated "Featured Category" spotlight section for Supermarket Display Racks, right above the full category grid |
| Full HD image gallery per rack, click to view | Every product page has an image gallery with click-to-zoom lightbox; `gallery.html` has all photos with category filters |
| Height/unit sizes: 6, 7, 8, 10 | `HEIGHT_OPTIONS_FT` in `site_data.py`, shown as size chips on every product page |
| MS instead of Stainless Steel | `MATERIAL` in `site_data.py` is set to MS (Mild Steel); no "stainless steel" wording anywhere in generated pages |

---

## 7. Common issues

- **"npm: command not found"** → install Node.js from [nodejs.org](https://nodejs.org) first.
- **Form submits but sheet stays empty** → check the terminal for the warning message;
  it usually means one of the four `.env` values is missing or the sheet wasn't shared
  with the service account email.
- **Changed site_data.py but site looks the same** → re-run `python3 build_site.py`,
  then hard-refresh your browser (Ctrl+Shift+R).
