/**
 * Sisley Paris Regional Map - Google Sheet Backend (Apps Script Web App)
 *
 * Setup (90 seconds):
 * 1. Create a new Google Sheet (e.g. "Sisley Paris Regional Map DB").
 * 2. Open Extensions -> Apps Script, replace Code.gs with this file, and Save.
 * 3. Optional: set EDIT_PIN below (leave "" if only you and your recipient have the link).
 * 4. Click Deploy -> New deployment -> Type: Web app
 *      - Execute as: Me
 *      - Who has access: Anyone
 * 5. Copy the Web App URL (ends in /exec) and paste it into the map's "Sheet Sync" panel
 *    (or send it to your assistant to hardcode into index.html for zero-setup mobile use).
 */

const SHEET_NAME = "Places";
const EDIT_PIN = ""; // Optional: e.g. "4829" to require a PIN for Add / Edit / Delete
const HEADERS = [
  "id",
  "region",
  "territory",
  "name",
  "category",
  "typeLabel",
  "lat",
  "lng",
  "address",
  "phone",
  "notes",
  "url",
  "lastVerified"
];

function removeEmptySheets_(ss, keepName) {
  const sheets = ss.getSheets();
  if (sheets.length <= 1) return 0;
  let removed = 0;
  sheets.forEach((sh) => {
    if (sh.getName() === keepName) return;
    if (ss.getSheets().length <= 1) return;
    if (sh.getLastRow() === 0 && sh.getLastColumn() === 0) {
      ss.deleteSheet(sh);
      removed++;
    }
  });
  return removed;
}

function getOrCreateSheet_() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  let sheet = ss.getSheetByName(SHEET_NAME);
  if (!sheet) {
    sheet = ss.insertSheet(SHEET_NAME);
  }
  if (sheet.getLastRow() === 0) {
    sheet.appendRow(HEADERS);
    sheet.setFrozenRows(1);
    sheet.getRange(1, 1, 1, HEADERS.length).setFontWeight("bold");
  }
  removeEmptySheets_(ss, SHEET_NAME);
  return sheet;
}

function readAllRows_(sheet) {
  const lastRow = sheet.getLastRow();
  if (lastRow < 2) return [];
  const values = sheet.getRange(2, 1, lastRow - 1, HEADERS.length).getValues();
  return values
    .filter((row) => String(row[0] || "").trim() !== "")
    .map((row) => ({
      id: String(row[0] || ""),
      region: String(row[1] || "caribbean"),
      territory: String(row[2] || ""),
      name: String(row[3] || ""),
      category: String(row[4] || "retail"),
      typeLabel: String(row[5] || ""),
      lat: Number(row[6]),
      lng: Number(row[7]),
      address: String(row[8] || ""),
      phone: String(row[9] || ""),
      notes: String(row[10] || ""),
      url: String(row[11] || ""),
      lastVerified: String(row[12] || "")
    }));
}

function itemToRow_(item) {
  return [
    String(item.id || ""),
    String(item.region || "caribbean"),
    String(item.territory || ""),
    String(item.name || ""),
    String(item.category || "retail"),
    String(item.typeLabel || ""),
    Number(item.lat),
    Number(item.lng),
    String(item.address || ""),
    String(item.phone || ""),
    String(item.notes || ""),
    String(item.url || ""),
    String(item.lastVerified || "")
  ];
}

function jsonOut_(obj) {
  return ContentService
    .createTextOutput(JSON.stringify(obj))
    .setMimeType(ContentService.MimeType.JSON);
}

function doGet(e) {
  try {
    const sheet = getOrCreateSheet_();
    const places = readAllRows_(sheet);
    return jsonOut_({
      ok: true,
      count: places.length,
      pinRequired: EDIT_PIN !== "",
      places: places
    });
  } catch (err) {
    return jsonOut_({ ok: false, error: String(err) });
  }
}

function doPost(e) {
  const lock = LockService.getScriptLock();
  try {
    lock.waitLock(15000);
    const raw = (e && e.postData && e.postData.contents) ? e.postData.contents : "{}";
    const payload = JSON.parse(raw);

    if (EDIT_PIN !== "" && String(payload.pin || "") !== EDIT_PIN) {
      return jsonOut_({ ok: false, error: "Invalid Edit PIN." });
    }

    const sheet = getOrCreateSheet_();
    const action = payload.action;

    if (action === "upsert" && payload.item && payload.item.id) {
      const id = String(payload.item.id);
      const rowData = itemToRow_(payload.item);
      const lastRow = sheet.getLastRow();
      let foundRow = -1;
      if (lastRow >= 2) {
        const ids = sheet.getRange(2, 1, lastRow - 1, 1).getValues();
        for (let i = 0; i < ids.length; i++) {
          if (String(ids[i][0]) === id) {
            foundRow = i + 2;
            break;
          }
        }
      }
      if (foundRow !== -1) {
        sheet.getRange(foundRow, 1, 1, HEADERS.length).setValues([rowData]);
      } else {
        sheet.appendRow(rowData);
      }
      return jsonOut_({ ok: true, action: "upsert", id: id });
    }

    if (action === "delete" && payload.id) {
      const id = String(payload.id);
      const lastRow = sheet.getLastRow();
      if (lastRow >= 2) {
        const ids = sheet.getRange(2, 1, lastRow - 1, 1).getValues();
        for (let i = ids.length - 1; i >= 0; i--) {
          if (String(ids[i][0]) === id) {
            sheet.deleteRow(i + 2);
            break;
          }
        }
      }
      return jsonOut_({ ok: true, action: "delete", id: id });
    }

    if (action === "replaceAll" && Array.isArray(payload.places)) {
      const lastRow = sheet.getLastRow();
      if (lastRow >= 2) {
        sheet.deleteRows(2, lastRow - 1);
      }
      if (payload.places.length > 0) {
        const rows = payload.places.map(itemToRow_);
        sheet.getRange(2, 1, rows.length, HEADERS.length).setValues(rows);
      }
      return jsonOut_({ ok: true, action: "replaceAll", count: payload.places.length });
    }

    return jsonOut_({ ok: false, error: "Unsupported action." });
  } catch (err) {
    return jsonOut_({ ok: false, error: String(err) });
  } finally {
    lock.releaseLock();
  }
}
