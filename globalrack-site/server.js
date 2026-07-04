// ============================================================
// server.js
// Serves the static site (public/) and handles the contact form
// via POST /api/contact — appends each submission to a Google
// Sheet. If Google Sheets isn't configured yet, it safely falls
// back to logging enquiries into a local file (leads-backup.csv)
// so you never lose a lead while you finish setup.
// ============================================================

require('dotenv').config();
const express = require('express');
const path = require('path');
const fs = require('fs');
const { google } = require('googleapis');

const app = express();
const PORT = process.env.PORT || 3000;

app.use(express.json());
app.use(express.static(path.join(__dirname, 'public')));

const BACKUP_FILE = path.join(__dirname, 'leads-backup.csv');

function appendToBackupCsv(row) {
  const header = 'timestamp,name,phone,email,city,product,message,page\n';
  if (!fs.existsSync(BACKUP_FILE)) {
    fs.writeFileSync(BACKUP_FILE, header);
  }
  const escape = (v) => `"${String(v || '').replace(/"/g, '""')}"`;
  const line = [
    row.timestamp, row.name, row.phone, row.email,
    row.city, row.product, row.message, row.page,
  ].map(escape).join(',') + '\n';
  fs.appendFileSync(BACKUP_FILE, line);
}

function sheetsConfigured() {
  return !!(
    process.env.GOOGLE_SERVICE_ACCOUNT_EMAIL &&
    process.env.GOOGLE_PRIVATE_KEY &&
    process.env.GOOGLE_SHEET_ID
  );
}

async function getSheetsClient() {
  const auth = new google.auth.JWT(
    process.env.GOOGLE_SERVICE_ACCOUNT_EMAIL,
    null,
    // Render literal \n in the .env value as real newlines
    process.env.GOOGLE_PRIVATE_KEY.replace(/\\n/g, '\n'),
    ['https://www.googleapis.com/auth/spreadsheets']
  );
  await auth.authorize();
  return google.sheets({ version: 'v4', auth });
}

async function appendToGoogleSheet(row) {
  const sheets = await getSheetsClient();
  const sheetName = process.env.GOOGLE_SHEET_TAB_NAME || 'Sheet1';
  await sheets.spreadsheets.values.append({
    spreadsheetId: process.env.GOOGLE_SHEET_ID,
    range: `${sheetName}!A:H`,
    valueInputOption: 'USER_ENTERED',
    insertDataOption: 'INSERT_ROWS',
    requestBody: {
      values: [[
        row.timestamp, row.name, row.phone, row.email,
        row.city, row.product, row.message, row.page,
      ]],
    },
  });
}

app.post('/api/contact', async (req, res) => {
  try {
    const { name, phone, email, city, product, message, page } = req.body || {};

    if (!name || !phone) {
      return res.status(400).json({ success: false, error: 'Name and phone are required.' });
    }

    const row = {
      timestamp: new Date().toISOString(),
      name, phone, email: email || '', city: city || '',
      product: product || '', message: message || '', page: page || '',
    };

    // Always keep a local backup copy, regardless of Sheets status
    appendToBackupCsv(row);

    if (sheetsConfigured()) {
      await appendToGoogleSheet(row);
    } else {
      console.warn(
        '[contact] Google Sheets not configured yet — lead saved to leads-backup.csv only. ' +
        'See README.md "Google Sheets setup" to enable it.'
      );
    }

    return res.json({ success: true });
  } catch (err) {
    console.error('[contact] Error handling submission:', err.message);
    return res.status(500).json({ success: false, error: 'Server error, please try again.' });
  }
});

// Health check
app.get('/api/health', (req, res) => {
  res.json({ ok: true, sheetsConfigured: sheetsConfigured() });
});

app.listen(PORT, () => {
  console.log(`\n GlobalRack site running at http://localhost:${PORT}`);
  console.log(
    sheetsConfigured()
      ? ' Google Sheets: connected ✔'
      : ' Google Sheets: NOT configured yet — leads are being saved to leads-backup.csv instead.\n   See README.md to connect Google Sheets.'
  );
});
